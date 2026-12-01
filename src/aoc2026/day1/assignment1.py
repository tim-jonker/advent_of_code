import math
import operator
from collections import Counter
from typing import Any


def read_numbers(file_path: str) -> list[Any]:
    numbers = []
    with open(file_path) as f:
        for _, line in enumerate(f):
            line = line.replace("\n", "")
            numbers.append(int(line))
    return numbers


def most_common(file_path: str):
    numbers = read_numbers(file_path)

    counter = Counter(numbers)
    most_common = counter.most_common(3)
    print(f"Most common numbers: {most_common}")
    product = math.prod([k for k, v in most_common])
    print(f"Product of the counts of the three most common numbers: {product}")
    return product

def least_common(file_path: str):
    numbers = read_numbers(file_path)
    counter = Counter(numbers)
    least_common = sorted(counter.items(), key=operator.itemgetter(1), reverse=False)[:3]

    product = math.prod([k for k, v in least_common])
    print(f"Product of the counts of the three most common numbers: {product}")


    return product


if __name__ == '__main__':
    # most_common("./input1.txt")
    least_common("./input1.txt")