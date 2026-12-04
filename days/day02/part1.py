import argparse
from pathlib import Path


_COLOURS = "roygbv"


def _rainbow():
    while True:
        yield from _COLOURS


def solve(text: str) -> int | str:
    colours = _rainbow()
    next(colours)  # Prime the generator so we start on red
    travelled = 0

    for letter in text.strip():
        if letter not in _COLOURS:
            raise ValueError(f"Invalid waypoint colour: {letter!r}")
        travelled += 1
        while next(colours) != letter:
            travelled += 1

    return travelled


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    args = parser.parse_args()
    print(solve(args.input.read_text(encoding="utf-8")))
