from collections import Counter
from math import prod
from operator import itemgetter


def main():
    with open("input") as f:
        ids = Counter(int(line.strip()) for line in f)
        
    order_by_freq = sorted(ids.items(), key=itemgetter(1))

    most_common = order_by_freq[-3:]
    print(f"Three most common IDs {most_common}")
    print(f"Product: {prod(item[0] for item in most_common)}")
    
    least_common = order_by_freq[:3]
    print(f"Three least common IDs {least_common}")
    print(f"Product: {prod(item[0] for item in least_common)}")


if __name__ == "__main__":
    main()
