import argparse
from collections import Counter
from pathlib import Path

from days.day02 import part1


def solve(text: str) -> int | str:
    counts = Counter(text.strip())
    program = "".join(colour * counts[colour] for colour in "rvbgyo")
    return part1.solve(program)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    args = parser.parse_args()
    print(solve(args.input.read_text(encoding="utf-8")))
