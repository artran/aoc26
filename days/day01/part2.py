import argparse
from collections import Counter
from pathlib import Path


def solve(text: str) -> int | str:
    tally = Counter()

    for line in text.splitlines():
        tally[line] += 1

    popular = tally.most_common()
    return int(popular[-3][0]) * int(popular[-2][0]) * int(popular[-1][0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    args = parser.parse_args()
    print(solve(args.input.read_text(encoding="utf-8")))
