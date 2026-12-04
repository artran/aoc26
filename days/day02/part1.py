import argparse
from pathlib import Path


def _rainbow():
    while True:
        yield from "roygbv"


def solve(text: str) -> int | str:
    colours = _rainbow()

    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    args = parser.parse_args()
    print(solve(args.input.read_text(encoding="utf-8")))
