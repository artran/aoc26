import io
import os
from contextlib import redirect_stderr, redirect_stdout
from email.message import Message
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import aoc

URL = "https://adventofcode.com/2026/day/2"
PART1 = b'''<article class="day-desc"><h2>Part One</h2><p>Example:</p>
<pre><code>  a&amp;<em>b</em>\n\nc&lt;d\n</code></pre></article>'''
PART2 = b'''<article class="day-desc"><h2>Part Two</h2>
<pre><code>new example\n</code></pre></article>'''
INPUT = b"one\r\ntwo\r\n"


def response(body: bytes, content_type: str) -> io.BytesIO:
    result = io.BytesIO(body)
    result.headers = Message()
    result.headers["Content-Type"] = f"{content_type}; charset=utf-8"
    return result


class DailyToolsTest(unittest.TestCase):
    def setUp(self):
        self.days = Path(self.enterContext(TemporaryDirectory()))
        self.folder = self.days / "day02"
        self.enterContext(patch.object(aoc, "DAYS", self.days))
        self.enterContext(patch.dict(os.environ, {"AOC_CONTACT": "test@example.com"}, clear=True))
        self.enterContext(redirect_stdout(io.StringIO()))
        self.errors = self.enterContext(redirect_stderr(io.StringIO()))
        self.open_url = self.enterContext(patch.object(aoc, "urlopen"))

    def test_fetch_caches_story_examples_and_input(self):
        os.environ["AOC_SESSION"] = "test-session"
        self.open_url.side_effect = [response(PART1, "text/html"), response(INPUT, "text/plain")]

        aoc.main(["2"])

        story = self.folder / "part1.html"
        self.assertIn("<h2>Part One</h2>", story.read_text())
        self.assertEqual((self.folder / "part1-example-01.txt").read_bytes(), b"  a&b\n\nc<d\n")
        self.assertEqual((self.folder / "input.txt").read_bytes(), INPUT)
        self.assertTrue((self.folder / "part2.py").is_file())
        self.assertFalse((self.folder / "part2.html").exists())
        requests = [call.args[0] for call in self.open_url.call_args_list]
        self.assertEqual([request.full_url for request in requests], [URL, f"{URL}/input"])
        self.assertEqual(requests[1].get_header("Cookie"), "session=test-session")
        self.assertIn("test@example.com", requests[1].get_header("User-agent"))

        os.environ.clear()
        aoc.main(["2"])
        self.assertEqual(self.open_url.call_count, 2)

    def test_part2_fetches_only_story_and_leaves_existing_files(self):
        self.open_url.return_value = response(PART1, "text/html")
        aoc.main(["2", "--story-only"])
        self.assertIsNone(self.open_url.call_args.args[0].get_header("Cookie"))
        solution = self.folder / "part2.py"
        solution.write_text("# my solution\n")
        (self.folder / "input.txt").write_bytes(INPUT)
        os.environ["AOC_SESSION"] = "test-session"
        self.open_url.return_value = response(PART1 + PART2, "text/html")

        aoc.main(["2", "--part2"])
        aoc.main(["2", "--part2"])

        self.assertEqual(self.open_url.call_count, 2)
        self.assertEqual(self.open_url.call_args.args[0].full_url, URL)
        self.assertIn("Part Two", (self.folder / "part2.html").read_text())
        self.assertEqual((self.folder / "part2-example-01.txt").read_text(), "new example\n")
        self.assertEqual(solution.read_text(), "# my solution\n")
        self.assertEqual((self.folder / "input.txt").read_bytes(), INPUT)

    def test_locked_part2_does_not_create_a_cache_marker(self):
        os.environ["AOC_SESSION"] = "test-session"
        self.open_url.return_value = response(PART1, "text/html")

        with self.assertRaises(SystemExit) as error:
            aoc.main(["2", "--part2"])

        self.assertEqual(error.exception.code, 1)
        self.assertIn("Part 2 is still locked", self.errors.getvalue())
        self.assertFalse((self.folder / "part2.html").exists())

    def test_input_only_requires_a_session_before_making_requests(self):
        with self.assertRaises(SystemExit) as error:
            aoc.main(["2", "--input-only"])

        self.assertEqual(error.exception.code, 1)
        self.assertIn("AOC_SESSION", self.errors.getvalue())
        self.open_url.assert_not_called()

    def test_input_only_does_not_cache_html_as_input(self):
        os.environ["AOC_SESSION"] = "test-session"
        self.open_url.return_value = response(b"<html>Sign in</html>", "text/html")

        with self.assertRaises(SystemExit) as error:
            aoc.main(["2", "--input-only"])

        self.assertEqual(error.exception.code, 1)
        self.assertEqual(self.open_url.call_args.args[0].full_url, f"{URL}/input")
        self.assertFalse((self.folder / "input.txt").exists())
