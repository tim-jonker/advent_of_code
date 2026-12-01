from src.aoc2026.day1.assignment1 import most_common, least_common


def test_most_common():
    product = most_common("/Users/tim.jonker/Documents/GitHub/advent_of_code/src/aoc2026/day1/test/test_input1.txt")
    assert product == 186276

def test_least_common():
    product = least_common("/Users/tim.jonker/Documents/GitHub/advent_of_code/src/aoc2026/day1/test/test_input1.txt")
    assert product == 193050