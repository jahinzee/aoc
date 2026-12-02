#!/usr/bin/env python3

# (Incomplete!) Solution for "Gift Shop", Day 2, Advent of Code 2025
# <https://adventofcode.com/2025/day/2>
#
# Author: jahinzee

import fileinput
from itertools import combinations
from typing import Iterator

# Storing data as tuple[tuple[int, ...], ...].
#
with fileinput.input(encoding="utf-8") as f:
    data = tuple(tuple(int(c) for c in line.strip()) for line in f)

# ******** Part A ********


def digit_tuple_to_val(bank: tuple[int, ...]) -> int:
    len_bank = len(bank) - 1
    return sum(value * (10 ** (len_bank - place)) for place, value in enumerate(bank))


print(digit_tuple_to_val(tuple()))


def get_largest_joltage(bank: tuple[int, ...], batteries: int = 2) -> int:
    return max(digit_tuple_to_val(subbank) for subbank in combinations(bank, batteries))


largest_joltages = (get_largest_joltage(b) for b in data)
print(sum(largest_joltages))

# ******** Part B ********


def find_targets_in_window(bank: list[int], window_size: int) -> set[int]:
    output = set[int]()

    number_of_targets = len(bank) - 12

    for target_value in range(1, 10):
        for idx, value in enumerate(bank[:window_size]):
            if value == target_value:
                output.add(idx)
            if len(output) >= number_of_targets:
                return output
    return output


def get_final_targets(bank: tuple[int, ...]) -> set[int]:
    with_index = tuple(enumerate(bank))
    sorted_with_index = sorted(with_index, key=lambda v: v[1])
    return set(sorted(idx for idx, _ in sorted_with_index)[:3])


def find_valid_joltage_values(bank: tuple[int, ...]) -> Iterator[int]:
    seen = set[int]()
    final_targets = get_final_targets(bank)
    # print(f"{final_targets=}")
    for window_size in range(3, len(bank)):
        targets = find_targets_in_window(bank, window_size)
        # print(f"{targets=}")

        new_joltage = tuple(d for idx, d in enumerate(bank) if idx not in targets)

        # print(digit_tuple_to_val(new_joltage))
        value = digit_tuple_to_val(new_joltage)
        if value not in seen:
            # print(value)
            yield value
            seen.add(value)
        # if targets == final_targets:
        # return


def get_largest_joltage_b(bank: tuple[int, ...]) -> int:
    return max(find_valid_joltage_values(bank))


largest_joltages = (get_largest_joltage_b(b) for b in data)
print(sum(largest_joltages))
