# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/2

from ast import pattern
from tracemalloc import start

from ...base import TextSolution, answer


class Solution(TextSolution):
    _year = 2026
    _day = 2

    pattern = "roygbv"
    
    def get_distance(self, pos: int, c: str) -> int:
        dist = 0
        if self.pattern[pos] == c:
            return len(self.pattern), pos
        while self.pattern[pos] != c:
            pos = (pos + 1) % len(self.pattern)
            dist += 1
        return dist, pos
    
    def get_best(self, c: str, remaining: list[str]) -> int:
            if c in remaining:
                remaining.remove(c)
                return c
            pos = self.pattern.index(c)
            for i in range(len(self.pattern)):
                r = self.pattern[(pos - i) % len(self.pattern)]
                if r in remaining:
                    remaining.remove(r)
                    return r

    def get_total_distance(self, program: str) -> int:
        dist = 0
        pos = 0
        for c in program:
            d, pos = self.get_distance(pos, c)
            dist += d
        return dist

    @answer(3475)
    def part_1(self) -> int:
        return self.get_total_distance(self.input)

    @answer(5677)
    def part_2(self) -> int:
        remaining = list(self.input)
        new_program = ""
        c = "r"
        for _ in range(len(self.input)):
            c = self.get_best(c, remaining)
            new_program += c
        return self.get_total_distance(new_program)

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
