import operator
from itertools import batched, zip_longest
from functools import reduce

# Treat each colour as a power of two, so we can map each character in
# the input to a bit mask of the colours that *could* be present in this
# slot
COLOUR_MAP = {
    "r": 1,
    "o": 1 << 1,
    "y": 1 << 2,
    "g": 1 << 3,
    "b": 1 << 4,
    "v": 1 << 5,
    "?": 0b111111,
}


def min_chunk(bc):
    for n in range(1, len(bc) + 1):
        # a barcode is printable from a sequence of length n if, when we
        # split the barcode into "rows" of length n, every column contains
        # at most one distinct symbol other than ?.  Given the bitmap
        # representation this means ANDing together the masks in the column
        # and checking that the result is not zero (a zero means there are
        # conflicting bits in two or more rows of the same column).
        chunks = list(batched(bc, n))
        for col in zip_longest(*chunks, fillvalue=0b111111):  # pad last chunk with ?
            if reduce(operator.and_, col, initial=0b111111) == 0:
                break
        else:
            return n

    return len(bc)


def main():
    barcodes: list[list[int]] = []
    with open("input") as f:
        for line in f:
            line = line.strip()
            barcodes.append([COLOUR_MAP[ch] for ch in line])

    total_instructions = 0
    for bc in barcodes:
        total_instructions += min_chunk(bc)

    print(f"Total instructions (part 1): {total_instructions}")

    big_barcode = []
    for bc in barcodes:
        big_barcode.extend(bc)

    print(f"Total instructions (part 2): {min_chunk(big_barcode)}")


if __name__ == "__main__":
    main()
