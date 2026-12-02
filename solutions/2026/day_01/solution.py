# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/1


from math import prod

from ...base import IntSplitSolution, answer
from collections import defaultdict


class Solution(IntSplitSolution):
    _year = 2026
    _day = 1

    counts = defaultdict(int)
    
    @answer(43117448)
    def part_1(self) -> int:
        for num in self.input:
            self.counts[num] += 1
        sorted_counts = dict(sorted(self.counts.items(), reverse=True, key=lambda x: x[1]))
        return prod(list(sorted_counts.keys())[:3])

    @answer(9623400)
    def part_2(self) -> int:
        sorted_counts = dict(sorted(self.counts.items(), key=lambda x: x[1]))
        return prod(list(sorted_counts.keys())[:3])

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
