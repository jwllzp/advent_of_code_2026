# https://adventofcode.com/2026/day/4
import re
from enum import unique
from itertools import combinations_with_replacement, cycle, permutations

from days.runner import run


def parse(
    text: str,
) -> list[str]:
    return text.strip().split("\n")


def is_valid_program(
    program: str,
    code: str,
) -> bool:
    for char1, char2 in zip(cycle(program), code):
        if char2 == "?":
            continue
        if char1 != char2:
            return False
    return True


def program_permutations(
    patterns,
    n,
    max_len,
):
    seen = set()
    for comb in combinations_with_replacement(patterns, n):
        for perm in permutations(comb):
            if (perm := "".join(perm)) in seen or len(perm) > max_len:
                continue
            yield perm
            seen.add(perm)


def get_shortest_sequence_length(
    code: str,
) -> int:
    if all(i == "?" for i in code):
        return 1
    known = [(idx, char) for idx, char in enumerate(code) if char != "?"]
    for period in range(1, len(code) + 1):
        seen = {}
        for idx, char in known:
            k = idx % period
            if k not in seen:
                seen[k] = char
                continue

            if char != seen[k]:
                break
        else:
            return period


def part1(
    text: str,
) -> int:
    codes = parse(text)
    return sum(get_shortest_sequence_length(code) for code in codes)


def part2(
    text: str,
) -> int:
    codes = parse(text)
    code = "".join(codes)
    return get_shortest_sequence_length(code)


if __name__ == "__main__":
    run(__file__, part1, part2)
