# Solution for "Foggy Forest", Day 3, Advent of Code 2026
# <https://adventofcode.com/2026/day/3>
#
# Author: Jahin Z. <git@jahinzee.net>

import fileinput
from collections.abc import Iterator
from itertools import dropwhile
from time import sleep
from typing import NamedTuple

# Storing data as tuple[tuple[bool, ...], ...], where True is a tree.
#
with fileinput.input() as f:
    data = tuple(tuple(c == "#" for c in l.strip()) for l in f)


# ******** Part A ********


height, width = len(data), len(next(iter(data)))


class Square(NamedTuple):
    x: int
    y: int
    length: int


def diagonal_ray(
    x: int,
    y: int,
) -> Iterator[tuple[int, int]]:
    yield from dropwhile(lambda c: c == (x, y), zip(range(x, height), range(y, width)))


def get_tree_corners() -> Iterator[tuple[int, int]]:
    for iy, y in enumerate(data):
        for ix, x in enumerate(y):
            if x:
                yield (ix, iy)


def get_squares_from_nw_corner(x: int, y: int) -> Iterator[Square]:
    possible_corners = ((ix, iy) for ix, iy in diagonal_ray(x, y) if data[iy][ix])
    square_corners = (
        Square(ix, iy, ix - x)
        for ix, iy in possible_corners
        if data[iy][x] and data[y][ix]
    )

    yield from square_corners


tree_corners = tuple(get_tree_corners())
squares = tuple(sq for x, y in tree_corners for sq in get_squares_from_nw_corner(x, y))

square_count = sum(1 for _ in set(squares))

print(square_count)


# ******** Part B ********
# Incomplete!

# class RotatedSquare(NamedTuple):
#     x: int
#     y: int
#     length: int
#     rotation: int  # in range(4)


# def get_rotation_factor(rotation: int) -> tuple[int, int]:
#     # 0 -> 1, 1
#     #

# def diagonal_ray(x: int, y: int, rotation: int) -> Iterator[tuple[int, int]]:
#     yield from zip(range(x + 1, width), range(y + 1, width))


def demo():

    grid_size = 20

    def plot(*overrides: tuple[int, int]):
        for iy in range(grid_size):
            for ix in range(grid_size):
                print("#" if (ix, iy) in overrides else ".", end=" ")
            print()

    def pause_clear():
        sleep(0.5)
        print("\033c")

    def diagonal_ray(
        x: int,
        y: int,
        hs: int = 1,
        ws: int = 1,
    ) -> Iterator[tuple[int, int]]:
        ix, iy = x, y
        step = 0
        while ix < grid_size and iy < grid_size:
            yield ix, iy
            step += 1
            ix, iy = x + (step * ws), y + (step * hs)

    def vertical_ray(
        x: int,
        y: int,
        hs: int = 1,
        ws: int = 1,
    ) -> Iterator[tuple[int, int]]:
        yield from diagonal_ray(x, y, 0, ws)

    def horizontal_ray(
        x: int,
        y: int,
        hs: int = 1,
        ws: int = 1,
    ) -> Iterator[tuple[int, int]]:
        yield from diagonal_ray(x, y, hs + 1, 0)

    print("\033c")

    def make_expanding_box(x, y, hs=1, ws=1):
        for c in zip(
            diagonal_ray(x, y, hs, ws),
            vertical_ray(x, y, hs, ws),
            horizontal_ray(x, y, hs, ws),
        ):
            plot((x, y), *c)
            pause_clear()

    make_expanding_box(5, 5, hs=2)
