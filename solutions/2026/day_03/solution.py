# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/3

from ...base import StrSplitSolution, answer
from ...utils.graphs import parse_grid

import math

angle = math.radians(45)
cos_a = math.cos(angle)
sin_a = math.sin(angle)

import math

def rotate_grid(grid, angle=45):
    """Rotate a discrete (y, x) grid counterclockwise."""

    angle = math.radians(angle)
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    # Determine the original grid boundaries.
    ys = [p[0] for p in grid]
    xs = [p[1] for p in grid]

    min_y, max_y = min(ys), max(ys)
    min_x, max_x = min(xs), max(xs)

    # Center of the original grid.
    cy = (min_y + max_y) / 2
    cx = (min_x + max_x) / 2

    # Rotate the four corners to determine output boundaries.
    corners = [
        (min_y, min_x), (min_y, max_x),
        (max_y, min_x), (max_y, max_x)
    ]

    rotated_corners = [
        (
            cy + (y - cy) * cos_a + (x - cx) * sin_a,
            cx - (y - cy) * sin_a + (x - cx) * cos_a
        )
        for y, x in corners
    ]

    out_min_y = math.floor(min(p[0] for p in rotated_corners))
    out_max_y = math.ceil(max(p[0] for p in rotated_corners))
    out_min_x = math.floor(min(p[1] for p in rotated_corners))
    out_max_x = math.ceil(max(p[1] for p in rotated_corners))

    # Inverse-map each output cell to its nearest source cell.
    rotated = {}

    for y in range(out_min_y, out_max_y + 1):
        for x in range(out_min_x, out_max_x + 1):

            dy = y - cy
            dx = x - cx

            # Inverse rotation.
            src_y = round(cy + dy * cos_a - dx * sin_a)
            src_x = round(cx + dy * sin_a + dx * cos_a)

            if (src_y, src_x) in grid:
                rotated[(y, x)] = grid[(src_y, src_x)]

    return rotated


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

    # # @answer(1234)
    def part_2(self) -> int:
        # trees = dict(filter(lambda x: x[1] == "#", parse_grid(self.input).items())).keys()
        # print(trees)
        pass

    # # @answer((352, 4567))
    # def solve(self) -> tuple[int, int]:
    #     # pass
