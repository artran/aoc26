from itertools import islice

import pytest

from days.day02.part1 import _rainbow
from days.day02.part1 import solve as solve_p1
from days.day02.part2 import solve as solve_p2

testdata_p1 = [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
]

testdata_p2 = [
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
]


def test_rainbow_repeats_colors_in_order():
    assert "".join(islice(_rainbow(), 14)) == "roygbvroygbvro"


def test_solve_rejects_unknown_colour():
    with pytest.raises(ValueError, match="Invalid waypoint colour: 'x'"):
        solve_p1("ox")


@pytest.mark.parametrize("sample, expected", testdata_p1)
def test_sample_p1(sample, expected):
    assert solve_p1(sample) == expected


@pytest.mark.parametrize("sample, expected", testdata_p2)
def test_sample_p2(sample, expected):
    assert solve_p2(sample) == expected
