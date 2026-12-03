from itertools import pairwise

CYCLE = "roygbv"
L = len(CYCLE)


def main():
    with open("input") as f:
        data = f.read().strip()
    points = [CYCLE.index(p) for p in data]
    # insert an "r" at the front to mark the start position
    points.insert(0, 0)

    print(f"Distance travelled (original): {calc_distance(points)}")

    ideal_order = (0, 5, 4, 3, 2, 1)
    sorted_points = sorted(points, key=lambda p: ideal_order[p])

    print(f"Distance travelled (longest): {calc_distance(sorted_points)}")


def calc_distance(points: list[int]) -> int:
    distance = 0
    for a, b in pairwise(points):
        # if b-a is zero then we need to move a full cycle
        distance += (b - a) % L or L
    return distance


if __name__ == "__main__":
    main()
