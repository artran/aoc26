from itertools import islice

from days.day02.part1 import _rainbow


def test_rainbow_repeats_colors_in_order():
    assert "".join(islice(_rainbow(), 14)) == "roygbvroygbvro"
