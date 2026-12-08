from math import isqrt

def assignment1(file_path: str) -> str:
    with open(file_path) as f:
        lines = f.readlines()

    seed = lines[0].split(" ")[-1].replace("\n", "")
    start = int(lines[1].split(" ")[-1].replace("\n", "")) - 1
    length = int(lines[2].split(" ")[-1].replace("\n", ""))

    my_string = seed
    step = 0

    while len(my_string) < start + length:
        characters_to_copy = my_string[step:step + step + 1]
        my_string += characters_to_copy[::-1]
        step += 1

    return my_string[start:start + length]


def get_character(seed: str, index: int) -> str:
    while index >= len(seed):
        x = index - len(seed)

        # Determine the step in which the character was appended.
        step = (isqrt(len(seed) * x + 1) - 1) // 2

        # Determine where the appended block starts.
        block_start = step * (step + 1) // 2

        # Determine the offset within the appended block.
        offset = x - block_start

        # Map back to the original character index.
        index = 2 * step - offset

    return seed[index]


def assignment2(file_path: str) -> str:
    with open(file_path) as f:
        lines = f.readlines()

    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1]) - 1 + 100000000000000
    length = int(lines[2].split()[-1])

    return "".join(
        get_character(seed, index)
        for index in range(start, start + length)
    )



if __name__ == '__main__':
    result1 = assignment1("./input.txt")
    print(result1)
    result2 = assignment2("./input.txt")
    print(result2)