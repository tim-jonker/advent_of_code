import pytest

from src.aoc2026.day5.assignment import assignment1, assignment2, read_buttons


def test_assignment1():
    buttons = read_buttons('./input.txt')
    result = assignment1(buttons)
    assert result == 4268


def test_assignment2():
    buttons = read_buttons('./input.txt')
    result = assignment2(buttons)
    assert result == 35332647