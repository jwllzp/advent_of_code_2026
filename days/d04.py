# https://adventofcode.com/2026/day/4
from enum import unique
import re

from days.runner import run
from itertools import cycle, combinations_with_replacement, permutations


def parse(text: str) -> list[str]:
    return text.strip().split("\n")

def is_valid_program(program: str, code: str) -> bool:
    for char1, char2 in zip(cycle(program), code):
        if char2 == "?":
            continue
        if char1 != char2:
            return False
    return True

def program_permutations(patterns, n, max_len):
    seen = set()
    for comb in combinations_with_replacement(patterns, n):
        for perm in permutations(comb):
            if (perm := "".join(perm)) in seen or len(perm) > max_len:
                continue
            yield perm
            seen.add(perm)

def get_shortest_sequence_length(code: str) -> int:
    if all(i == "?" for i in code):
        return 1

    unique_patterns = list(set(i for i in  re.split(r"\?+", code) if i))
    total_unique_patterns = len(unique_patterns)

    for i in range(total_unique_patterns - 1, len(code)+1):
        # print("\n")
        # print(20*"-")
        # print("i", i)
        # print(unique_patterns)
        for program in program_permutations(unique_patterns, i, len(code)):
            # print("\t", program)
            if is_valid_program(program, code):
                # print("code", code)
                # print("valid program", program)
                # print("==============")
                return len(program)
        unique_patterns += unique_patterns
        # breakpoint()


    raise ValueError(f"No combination found: {code}")

def part1(text: str) -> int:
    codes = parse(text)
    return sum(get_shortest_sequence_length(code) for code in codes)

def part2(text: str) -> int:
    raise NotImplementedError
    codes = parse(text)
    code = "".join(codes)
    return get_shortest_sequence_length(code)


if __name__ == "__main__":
    run(__file__, part1, part2)
