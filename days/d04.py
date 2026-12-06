# https://adventofcode.com/2026/day/4

from multiprocessing.sharedctypes import Value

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

def unique_permutations(program, n):
    cache = set()
    for perm in permutations(program, n):
        if perm not in cache:
            yield "".join(perm)
        cache.add(perm)

def get_shortest_sequence_length(code: str) -> int:
    if all(i == "?" for i in code):
        return 1

    unique_characters = set(i for i in code if i != "?")
    least_command_size = len(unique_characters) 

    for i in range(0, len(code) - least_command_size+1):
        programs = [
            "".join(j) 
            for j in combinations_with_replacement(unique_characters, least_command_size+i)
        if all(i in j for i in unique_characters)]
        for program in programs:
            for program_perm in unique_permutations(program, least_command_size+i):
                if is_valid_program(program_perm, code):
                    return least_command_size + i

    raise ValueError(f"No combination found: {code}")

def part1(text: str) -> int:
    codes = parse(text)
    return sum(get_shortest_sequence_length(code) for code in codes)

def part2(text: str) -> int:
    codes = parse(text)
    code = "".join(codes)
    return get_shortest_sequence_length(code)


if __name__ == "__main__":
    run(__file__, part1, part2)
