"""Download and organize Advent of Code 2026 puzzles for local use."""

import argparse
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

YEAR = 2026
DAY_COUNT = 12
DAYS = Path(__file__).resolve().parent / "days"

SOLUTION = '''import argparse
from pathlib import Path


def solve(text: str) -> int | str:
    raise NotImplementedError("Implement this part in solve()")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt"))
    args = parser.parse_args()
    print(solve(args.input.read_text(encoding="utf-8")))
'''


class FetchError(Exception):
    pass


def download(url: str, content_type: str, *, authenticated: bool = False) -> bytes:
    session = os.environ.get("AOC_SESSION", "").strip()
    if authenticated and not session:
        raise FetchError("Set AOC_SESSION to the session cookie from your signed-in browser.")
    contact = os.environ.get("AOC_CONTACT", "").strip()
    if not contact or not all(" " <= char <= "~" for char in contact):
        raise FetchError("Set AOC_CONTACT to your email or a contact URL for the User-Agent.")
    if session and not all("!" <= char <= "~" and char != ";" for char in session):
        raise FetchError("AOC_SESSION must contain only the session cookie value.")

    request = Request(url, headers={"User-Agent": f"aoc26 daily helper (contact: {contact})"})
    if session:
        request.add_unredirected_header("Cookie", f"session={session}")
    try:
        with urlopen(request, timeout=15) as response:
            if response.headers.get_content_type() != content_type:
                raise FetchError(f"Expected {content_type} from {url}; check your session and retry.")
            body = response.read()
    except HTTPError as error:
        hint = {
            400: "Check that AOC_SESSION is valid.",
            403: "Check that AOC_SESSION is valid.",
            404: "Check that this day has been released.",
            429: "Wait before making another request.",
        }.get(error.code, "Try again later.")
        raise FetchError(f"HTTP {error.code} for {url}. {hint}") from error
    except URLError as error:
        raise FetchError(f"Could not reach {url}: {error.reason}") from error
    if not body.strip():
        raise FetchError(f"Empty response from {url}.")
    return body


def write_once(path: Path, text: str) -> None:
    try:
        with path.open("x", encoding="utf-8", newline="\n") as file:
            file.write(text)
    except FileExistsError:
        pass


def fetch_story(folder: Path, url: str, *, part2: bool) -> None:
    marker = folder / ("part2.html" if part2 else "part1.html")
    if marker.is_file():
        print(f"Using cached {marker.name}")
        return

    page = download(url, "text/html", authenticated=part2)
    articles = BeautifulSoup(page, "html.parser").select("article.day-desc")
    if not articles:
        raise FetchError("No puzzle story found. Check that this day has been released.")
    if part2 and len(articles) < 2:
        raise FetchError("Part 2 is still locked. Solve Part 1 on the site and check AOC_SESSION.")

    for part, article in enumerate(articles[:2], start=1):
        for number, block in enumerate(article.find_all("pre"), start=1):
            write_once(folder / f"part{part}-example-{number:02}.txt", block.get_text())
        story = folder / f"part{part}.html"
        write_once(
            story,
            f'<!doctype html>\n<meta charset="utf-8">\n<base href="{url}">\n'
            f"<title>Advent of Code {YEAR} – Part {part}</title>\n{article}\n",
        )
        print(f"Story available in {story.name}")


def fetch_input(folder: Path, url: str) -> None:
    path = folder / "input.txt"
    if path.is_file():
        print("Using cached input.txt")
        return

    data = download(f"{url}/input", "text/plain", authenticated=True)
    try:
        with path.open("xb") as file:
            file.write(data)
    except FileExistsError:
        pass
    print("Puzzle input available in input.txt")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, metavar="DAY", help=f"day number (1–{DAY_COUNT})")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--story-only", action="store_true", help="fetch the puzzle story and examples only")
    mode.add_argument("--input-only", action="store_true", help="fetch your personal puzzle input only")
    mode.add_argument("--part2", action="store_true", help="fetch the story after you unlock Part 2")
    args = parser.parse_args(argv)
    if not 1 <= args.day <= DAY_COUNT:
        parser.error(f"DAY must be between 1 and {DAY_COUNT} for {YEAR}.")

    folder = DAYS / f"day{args.day:02}"
    url = f"https://adventofcode.com/{YEAR}/day/{args.day}"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        if not args.input_only:
            fetch_story(folder, url, part2=args.part2)
        if not (args.story_only or args.part2):
            fetch_input(folder, url)
        for part in (1, 2):
            write_once(folder / f"part{part}.py", SOLUTION)
    except (FetchError, OSError) as error:
        parser.exit(1, f"aoc: {error}\n")
    print(f"Day {args.day}: {folder}")


if __name__ == "__main__":
    main()
