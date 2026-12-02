from operator import itemgetter
from typing import Any, Counter


def read_program(input_file) -> list[Any]:
    program = []
    with open(input_file) as f:
        for line in f:
            for instruction in line:
                program.append(instruction)
    return program


def distance_travelled(program: list[Any]) -> int:
    total_steps = 0
    waypoints = ["r", "o", "y", "g", "b", "v"]
    double_waypoints = 2 * waypoints
    index = 0
    for instruction in program:
        found_index = double_waypoints.index(instruction, index + 1)
        steps = found_index - index
        total_steps += steps
        index = found_index % len(waypoints)

    return total_steps

def max_distance(program: list[Any]) -> int:
    total_distance = 0
    waypoints = ["r", "o", "y", "g", "b", "v"]
    double_waypoints = 2 * waypoints
    current_position = "r"
    counter = Counter(program)

    dima = {}
    for waypoint1 in waypoints:
        dima[waypoint1] = {}
        start_index = waypoints.index(waypoint1)
        for waypoint2 in waypoints:
            end_index = double_waypoints.index(waypoint2, start_index + 1)
            dima[waypoint1][waypoint2] = end_index - start_index

    while len(counter) > 0:
        current_position, max_distance = max(
            [(k, v) for k, v in dima[current_position].items() if k in counter], key=itemgetter(1)
        )
        total_distance += max_distance
        counter[current_position] -= 1
        if counter[current_position] == 0:
            del counter[current_position]

    return total_distance


if "__main__" == __name__:
    program = read_program("./input1.txt")
    result1 = distance_travelled(program)
    result2 = max_distance(program)
    print(f"Distance travelled {result1}, max distance {result2}")
