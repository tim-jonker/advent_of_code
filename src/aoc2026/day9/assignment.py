from __future__ import annotations

DIRECTIONS = {
    "#": set(),
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"},
}

PRINT_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

OPPOSITE = {
    "up": "down",
    "down": "up",
    "left": "right",
    "right": "left",
}

class Trace:
    def __init__(self, value: str):
        self.possible_shapes = (
            set(PRINT_TIMES) if value == "." else {value}
        )

    def is_damaged(self) -> bool:
        return len(self.possible_shapes) > 1

    def modify_based_on_neighbour(
        self, trace: Trace, direction: str
    ) -> bool:
        opposite = OPPOSITE[direction]

        possible_connections = {
            opposite in DIRECTIONS[shape]
            for shape in trace.possible_shapes
        }

        before = len(self.possible_shapes)

        self.possible_shapes = {
            shape
            for shape in self.possible_shapes
            if (direction in DIRECTIONS[shape])
            in possible_connections
        }

        if not self.possible_shapes:
            raise ValueError("No valid trace shapes remaining")

        return len(self.possible_shapes) != before

    def retrieve_symbol(self) -> str:
        if self.is_damaged():
            return "."

        return next(iter(self.possible_shapes))

    def print_time(self) -> int:
        return PRINT_TIMES.get(self.retrieve_symbol(), 0)


def read_grid(file_path: str):
    grid = {}
    with open(file_path) as file:
        for row_idx, row in enumerate(file):
            grid[row_idx] = {}
            for column_idx, column in enumerate(row.replace("\n", "")):
                grid[row_idx][column_idx] = Trace(column)
    return grid


def fill_grid(grid: dict[int, dict[int, Trace]]) -> bool:
    changed = False
    obstruction = Trace("#")

    for row_idx, columns in grid.items():
        for column_idx, trace in columns.items():
            if not trace.is_damaged():
                continue

            neighbours = {
                "up": (row_idx - 1, column_idx),
                "down": (row_idx + 1, column_idx),
                "left": (row_idx, column_idx - 1),
                "right": (row_idx, column_idx + 1),
            }

            for direction, (r, c) in neighbours.items():
                neighbour = grid.get(r, {}).get(c, obstruction)

                changed |= trace.modify_based_on_neighbour(
                    neighbour, direction
                )

    return changed


def assignment1(grid: dict[int, dict[int, Trace]]) -> int:
    while fill_grid(grid):
        pass

    return sum(
        trace.print_time() * (1 + row_idx + 1000 * column_idx)
        for row_idx, columns in grid.items()
        for column_idx, trace in columns.items()
    )



def assignment2(grid: dict[int, dict[int, str]]) -> int:
    return 0


if __name__ == '__main__':
    grid = read_grid('./input.txt')
    result1 = assignment1(grid)
    print(result1)
    # result2 = assignment2("./input.txt")
    # print(result2)