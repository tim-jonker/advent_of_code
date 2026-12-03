def read_grid(path):
    with open(path, "r") as file:
        grid = [list(line.strip()) for line in file]

    return grid

def contains_tree(grid, x, y):
    try:
        return x >= 0 and y >= 0 and grid[x][y] == "#"
    except IndexError:
        return False

def count_squares(grid):
    result = 0
    for row_idx, row in enumerate(grid[:int(len(grid) - 1)]):
        for col_idx, current in enumerate(row[:int(len(row) - 1)]):
            if current == "#":
                for size in range(1, min(len(grid) - row_idx, len(row) - col_idx)):
                    if contains_tree(grid, row_idx + size, col_idx) and contains_tree(grid, row_idx, col_idx + size) and contains_tree(grid, row_idx + size, col_idx + size):
                        result += 1

    return result

def get_corners(r, c, right, down):
    top_left = (r, c)
    top_right = (r + down, c + right)
    bottom_right = (top_right[0] + right, top_right[1] - down)
    bottom_left = (top_left[0] + right, top_left[1] - down)
    return [top_left, top_right, bottom_right, bottom_left]

def count_rotated_squares(grid):
    result = 0
    for row_idx, row in enumerate(grid[:int(len(grid) - 1)]):
        for col_idx, current in enumerate(row[:int(len(row) - 1)]):
            if current == "#":
                for right in range(1, len(row) - col_idx):
                    for down in range(len(grid) - row_idx):
                        if all(contains_tree(grid, corner[0], corner[1]) for corner in get_corners(row_idx, col_idx, right, down)):
                            result += 1
    return result







if "__main__" == __name__:
    grid = read_grid("./input1.txt")
    result1 = count_squares(grid)
    result2 = count_rotated_squares(grid)
    print(f"Assignment1 {result1}")
    print(f"Assignment2 {result2}")