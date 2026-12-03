# Solution for "Fulminating Farmland", Day 2, Advent of Code 2026
# <https://adventofcode.com/2026/day/2>
#
# Author: Jahin Z. <git@jahinzee.net>

import fileinput
from collections import Counter
from collections.abc import Iterator

# Storing data as str
#
with fileinput.input() as f:
    data = f.readline().strip()


# ******** Part A ********


COLOURS = "roygbv"


def colour_atoi(colour: str) -> int:
    return next(i for i, c in enumerate(COLOURS) if c == colour)


def colour_itoa(colour: int) -> str:
    return "roygbv"[colour]


def hour_modulo(n: int, d: int, /) -> int:
    """
    Performs modulo as an analogue clock would.
    If `n` is divisible by `d`, returns `d` instead of 0.

        hour_modulo(11, 12) == 11
        hour_modulo(12, 12) == 12  # instead of 0
        hour_modulo( 1, 12) ==  1
    """
    return ((n - 1) % d) + 1


def count_steps(current: int, target: int) -> int:
    return hour_modulo((target - current), 6)


def robot(program: str) -> Iterator[int]:
    current = 0
    for instruction in map(colour_atoi, program):
        yield count_steps(current, current := instruction)


distance = sum(robot(data))
print(distance)


# ******** Part B ********


def next_furthest_colours(colour: str) -> Iterator[str]:
    yield from (colour_itoa((colour_atoi(colour) - i) % 6) for i in range(6))


def get_furthest_order(instrs: set[str]) -> Iterator[str]:
    stack = [*instrs]
    current = stack.pop(stack.index("r"))
    while len(stack) != 0:
        yield current
        current = stack.pop(
            stack.index(next(
                n for n in next_furthest_colours(current)
                if n in stack)))  # fmt: skip
    yield current


def reorder_longest(program: str) -> str:
    counts = Counter(program)
    return "".join(o * counts[o] for o in get_furthest_order(set(counts.keys())))


reordered = reorder_longest(data)

new_distance = sum(robot(reordered))
print(new_distance)
