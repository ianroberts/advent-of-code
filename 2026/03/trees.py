from bisect import bisect_left

from bitarray import bitarray
from bitarray.util import count_and


def main():
    with open("input") as f:
        data = [bitarray((1 if ch == "#" else 0) for ch in line.strip()) for line in f]

    aligned_squares = 0
    for r1 in range(len(data)):
        for r2 in range(r1 + 1, len(data)):
            # Find all the columns that have a tree on both rows by ANDing the bitmaps
            matching_trees = data[r1] & data[r2]
            # We need all the pairs of ones that are exactly r2-r1 places apart - AND
            # the array with itself left-shifted r2-r1 places and count the resulting
            # ones
            aligned_squares += count_and(matching_trees, matching_trees << (r2 - r1))

    print(f"Total grid-aligned squares: {aligned_squares}")

    ## Part 2 - first create an index of the positions of 1 bits in every row
    index = [[i for i, val in enumerate(row) if val] for row in data]
    total_squares = 0

    # for a given tree at (r, c) we need to consider every other tree that is to the
    # right of it, and level-or-below, i.e. at (r2, c2) where r2 >= r and c2 > c and
    # see whether that could be the "top edge" of a rotated square - if dr = r2-r
    # and dc = c2-c, then it's a square if (r+dc, c-dr) and (r2+dc, c2-dr) are
    # also both trees.  In practice we can short circuit if any of these vectors
    # would put us outside the map.
    for r in range(len(data) - 1):
        for c in index[r]:  # only need to consider actual trees
            for r2 in range(r, len(data)):
                dr = r2 - r
                if c - dr < 0:
                    break
                # The bisect_left finds all trees in r2 that are to the right of c
                for c2_ix in range(bisect_left(index[r2], c + 1), len(index[r2])):
                    c2 = index[r2][c2_ix]
                    dc = c2 - c
                    if r2 + dc >= len(data):
                        break
                    if data[r + dc][c - dr] and data[r2 + dc][c2 - dr]:
                        total_squares += 1

    print(f"Total all squares: {total_squares}")


if __name__ == "__main__":
    main()
