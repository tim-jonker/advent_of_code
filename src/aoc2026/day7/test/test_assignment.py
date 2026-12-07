import pytest

from src.aoc2026.day7.assignment import assignment1, assignment2, read_graph


def test_assignment1():
    graph = read_graph('./input.txt')
    result = assignment1(graph, "SHOVEL")
    assert result == (10185, 13797)


def test_assignment2():
    graph = read_graph('./input2.txt')
    result = assignment2(graph, "F")
    assert result == (9960, 13817)