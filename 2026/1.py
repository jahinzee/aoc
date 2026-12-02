# Solution for "Dusty Shed", Day 1, Advent of Code 2026
# <https://adventofcode.com/2026/day/1>
#
# Author: Jahin Z. <git@jahinzee.net>

import fileinput
import operator
from collections import Counter
from collections.abc import Iterator
from functools import reduce

# Storing data as tuple[int, ...]
#
with fileinput.input() as f:
    data = tuple(int(i) for i in f)


# ******** Part A ********


id_counts = Counter(data)
common_ids = (v for v, _ in id_counts.most_common(3))
multiplied_ids = reduce(operator.mul, common_ids)

print(multiplied_ids)


# ******** Part B ********


def least_common(counter: Counter, n: int) -> Iterator[tuple[int, int]]:
    yield from (
        c for c, _ in zip(
            sorted(counter.items(), key=(lambda c: c[1])), 
            range(n)))  # fmt: skip  # Some ugly nested comprehension soup, but it works™.


least_common_ids = (v for v, _ in least_common(id_counts, 3))
multiplied_ids = reduce(operator.mul, least_common_ids)

print(multiplied_ids)
