from itertools import chain

def read_barcodes(path):
    with open(path, "r") as file:
        barcodes = [list(line.strip()) for line in file]

    return barcodes

def chunks(lst, n):
    """Yield successive n-sized chunks from lst."""
    for i in range(0, len(lst), n):
        sublist = lst[i:min(i + n, len(lst))]
        sublist += ["?"] * (n - len(sublist))
        yield sublist

def compare_chunk_to_instruction(chunk, instruction):
    for idx, (c, i) in enumerate(zip(chunk, instruction)):
        if i != c:
            if i == "?":
                instruction[idx] = c
            elif c == "?":
                continue
            else:
                return False
    return True

def get_instructions(barcode):
    for length in range(1, len(barcode) + 1):
        instruction = barcode[:length]
        if all(compare_chunk_to_instruction(chunk, instruction) for chunk in chunks(barcode, length)):
            return instruction
        else:
            continue

    return []


def assignment1(barcodes):
    total = 0
    for barcode in barcodes:
        total += len(get_instructions(barcode))
    return total

def assignment2(barcodes):
    barcode = list(chain.from_iterable(barcodes))
    total = len(get_instructions(barcode))
    return total


if "__main__" == __name__:
    barcodes = read_barcodes("./input1.txt")
    result1 = assignment1(barcodes)
    result2 = assignment2(barcodes)
    print(f"Assignment1 {result1}")
    print(f"Assignment2 {result2}")