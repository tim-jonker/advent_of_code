import pytest

from src.aoc2026.day6.assignment import assignment1, assignment2, read_graph


def test_assignment1():
    graph = read_graph('./input.txt')
    result = assignment1(graph)
    assert result == 6


def test_assignment2():
    graph = read_graph('./input.txt')
    known_coordinates = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20),
    }
    result = assignment2(graph, known_coordinates, 7)
    assert result == (12, 22)