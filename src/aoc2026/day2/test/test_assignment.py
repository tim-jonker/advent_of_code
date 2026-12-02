import pytest
from src.aoc2026.day2.assignment1 import distance_travelled, max_distance


@pytest.mark.parametrize("input,expected", [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
])
def test_distance_travelled(input, expected):
    result = distance_travelled(list(input))
    assert result == expected

@pytest.mark.parametrize("input,expected", [
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
])
def test_max_distance(input, expected):
    result = max_distance(list(input))
    assert result == expected