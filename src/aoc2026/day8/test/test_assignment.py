import pytest

from src.aoc2026.day8.assignment import assignment1, assignment2


def test_assignment1():
    result = assignment1('./input.txt')
    assert result == "dceacbed"


def test_assignment2():
    result = assignment2('./input.txt')
    assert result == "edebcaac"