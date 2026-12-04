from itertools import islice

import pytest

from days.day02.part1 import _rainbow, solve


def test_rainbow_repeats_colors_in_order():
    assert "".join(islice(_rainbow(), 14)) == "roygbvroygbvro"


testdata = [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
]


@pytest.mark.parametrize("sample, expected", testdata)
def test_sample(sample, expected):
    assert solve(sample) == expected


def test_solve_rejects_unknown_colour():
    with pytest.raises(ValueError, match="Invalid waypoint colour: 'x'"):
        solve("ox")
