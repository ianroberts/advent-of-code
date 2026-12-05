#### Functions for the button types
from typing import Callable


def append_digit(d: int):
    def fn(val: int):
        return val * 10 + d

    return fn


def mult_by(d: int):
    def fn(val: int):
        return val * d

    return fn


def div_by(d: int):
    def fn(val: int):
        return val // d

    return fn


def replace_digit(a: str, b: str):
    def fn(val: int):
        return int(str(val).replace(a, b))

    return fn


# This one doesn't have to be a higher-order function, it doesn't have
# any other parameters
def to_oct(val: int):
    return int(f"{val:o}")


def clamp(limit: int, fn: Callable[[int], int]) -> Callable[[int], int]:
    """
    Wrap a unary function to instead return the original input if the
    result of calling the function would be ``>= limit``
    """

    def clamped(val: int):
        newval = fn(val)
        return newval if newval < limit else val

    return clamped


def main():
    with open("input") as f:
        button_labels = f.read().strip().split(" ")

    buttons: list[Callable[[int], int]] = []
    for l in button_labels:
        fn: Callable[[int], int]
        if l == "[bksp]":
            fn = div_by(10)
        elif l == "[oct]":
            fn = to_oct
        elif "->" in l:
            fn = replace_digit(l[1], l[4])
        elif l.startswith("[*"):
            fn = mult_by(int(l[2:-1]))
        elif l.startswith("[/"):
            fn = div_by(int(l[2:-1]))
        else:
            fn = append_digit(int(l[1:-1]))

        buttons.append(clamp(10000, fn))

    # Initially the only number reachable in 0 presses is 0
    reachable_in_n: set[int] = {0}
    # keep track of all numbers reachable within n *or fewer* presses
    reachable_within_n: set[int] = {0}
    i = 0
    while True:
        reachable_in_i = set()
        for num in reachable_in_n:
            for button in buttons:
                reachable_in_i.add(button(num))

        if reachable_in_i <= reachable_within_n:
            # this step did not reach any new numbers - we can stop
            break

        i += 1
        reachable_in_n = reachable_in_i
        reachable_within_n.update(reachable_in_i)

        if i == 3:
            # part 1
            print(
                f"{len(reachable_within_n)} numbers reachable within {i} presses. "
                f"Max: {max(reachable_within_n)}"
            )
            print(
                f"Total of numbers reachable in {i} or fewer button "
                f"presses: {sum(reachable_within_n)}"
            )

    print(
        f"{len(reachable_within_n)} numbers reachable overall. "
        f"Max: {max(reachable_within_n)}"
    )
    print(
        f"Total of numbers reachable in {i} or fewer button "
        f"presses: {sum(reachable_within_n)}"
    )


if __name__ == "__main__":
    main()
