# Advent of Code 2026

Run `uv sync --locked` from the project folder. For downloads, set
`AOC_CONTACT` to an email address or URL where the site maintainer can reach you.
To fetch your input or the unlocked Part 2 story, also set `AOC_SESSION` to
the value of the `session` cookie from your signed-in browser's site storage
for `adventofcode.com`. Treat it like a password. Enter it without saving it
in shell history (this example is for Bash):

```bash
export AOC_CONTACT='you@example.com'
read -rsp 'Advent of Code session: ' AOC_SESSION; printf '\n'
export AOC_SESSION
```

## Each day

```bash
uv run python aoc.py 2                # Fetch story, examples, and personal input
open days/day02/part1.html            # Read the local story in your browser
```

The command creates two Python stubs in `days/day02/`. Implement `solve()` in
`part1.py` or `part2.py`. Both scripts use the same `input.txt` by default; pass
an example file to try it first:

```bash
uv run python days/day02/part1.py days/day02/part1-example-01.txt
uv run python days/day02/part1.py
```

Each `partN-example-XX.txt` is a preformatted block from that part's story, in
order. Some blocks show output or diagrams rather than sample input, so use
`partN.html` to see what each block means. Any examples written inline are kept
in the story.

Submit Part 1 in your browser. Once the site unlocks Part 2 for your account:

```bash
uv run python aoc.py 2 --part2
open days/day02/part2.html
uv run python days/day02/part2.py
```

Use `--story-only` to fetch the story and examples without personal input
(no session needed for the public story), or `--input-only` to fetch just the
personal input. The helper reuses cached downloads and never overwrites your
solutions. It does not submit answers or poll the site. Stories, examples, and
personal inputs are gitignored; keep them local per the
[Advent of Code FAQ](https://adventofcode.com/2026/about#faq_copying).

Run the offline tests with `uv run --locked python -m unittest discover -s tests`.
