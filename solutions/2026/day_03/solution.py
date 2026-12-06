# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/3

from ...base import StrSplitSolution, answer
from ...utils.graphs import parse_grid

import math

angle = math.radians(45)
cos_a = math.cos(angle)
sin_a = math.sin(angle)

import math


def find_squares(grid):
    points = [
        (y, x) for (y, x), value in grid.items()
        if value == '#'
    ]

    point_set = set(points)
    squares = set()

    for i, (y1, x1) in enumerate(points):
        for j in range(i + 1, len(points)):
            y2, x2 = points[j]

            # Vector representing one side of the square
            dy = y2 - y1
            dx = x2 - x1

            # Try finding 3rd and 4th corners with lines in two perpendicular directions
            for py, px in ((-dx, dy), (dx, -dy)):

                # Calculate the other two corners
                c = (y2 + py, x2 + px)
                d = (y1 + py, x1 + px)

                if c in point_set and d in point_set:
                    squares.add(
                        tuple(sorted(((y1, x1), (y2, x2), c, d)))
                    )

    return squares

class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    straight_squares = set()
    grid = {}

    @answer(352)
    def part_1(self) -> int:
        self.grid = parse_grid(self.input)
        for y in range(len(self.input)):
                for x in range (len(self.input[0])):
                    for xx in range(x, len(self.input[0])+1):
                        for l in range(x+1, len(self.input[0])+1):
                            if xx+l > len(self.input[0]) or y+l > len(self.input):
                                break
                            if self.grid.get((y, xx)) == "#" and self.grid.get((y, xx+l)) == "#" and self.grid.get((y+l, xx)) == "#" and self.grid.get((y+l, xx+l)) == "#":
                                self.straight_squares.add((y, xx, l))
                                # print(f"Found square at ({y}, {xx}) with size {l}")

        return len(self.straight_squares)

    @answer(1794)
    def part_2(self) -> int:
        all_trees = set()
        trees = dict(filter(lambda x: x[1] == "#", parse_grid(self.input).items())).keys()
        for a in trees:
            for b in trees:
                if a == b:
                    continue
                for c in trees:
                    if c == a or c == b:
                        continue
                    (dy1, dx1) = (b[0] - a[0], b[1] - a[1])
                    (dy2, dx2) = (c[0] - b[0], c[1] - b[1])
                    if dy1*dy2 + dx1*dx2 != 0:
                        continue
                    if dx1*dx1 + dy1*dy1 != dx2*dx2 + dy2*dy2:
                        continue
                    d = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
                    if d in trees:
                        all_trees.add(frozenset([a, b, c, d]))
        print(all_trees)
        return len(all_trees)

    @answer((352, 1794))
    def solve(self) -> tuple[int, int]:
        # Chat GPT found O(n**2) solution for part 2 vice O(n**3) brute force
        return self.part_1(), len(find_squares(self.grid))
