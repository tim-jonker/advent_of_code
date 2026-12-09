import pytest

from src.aoc2026.day9.assignment import assignment1, assignment2, read_grid


def test_assignment1():
    grid = read_grid('./input.txt')
    result = assignment1(grid)
    assert result == 1853455


def test_assignment2():
    result = assignment2('./input.txt')
    assert result == "edebcaac"