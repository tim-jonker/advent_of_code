import pytest
from src.aoc2026.day3.assignment import count_squares, read_grid, count_rotated_squares


@pytest.mark.parametrize("input,expected", [
    ("./input1.txt", 1),
    ("./input2.txt", 1),
    ("./input3.txt", 1),
    ("./input4.txt", 1),
    ("./input5.txt", 2),
    ("./input6.txt", 2),
    ("./input7.txt", 2),
    ("./input8.txt", 2),
])
def test_count_squares(input, expected):
    grid = read_grid(input)
    result = count_squares(grid)
    assert result == expected


@pytest.mark.parametrize("input,expected", [
    ("./input1.txt", 1),
    ("./input_rotated2.txt", 1),
    ("./input_rotated3.txt", 1),
    ("./input_rotated4.txt", 1),
    ("./input_rotated5.txt", 6),
    ("./input_rotated6.txt", 6),
    ("./input_rotated7.txt", 5),
    ("./input_rotated8.txt", 196),
])
def test_count_squares(input, expected):
    grid = read_grid(input)
    result = count_rotated_squares(grid)
    assert result == expected