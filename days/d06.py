# https://adventofcode.com/2026/day/6

from days.runner import run
from collections import defaultdict


def parse(
    text: str,
):
    grid = defaultdict(set)
    for line in text.strip().split("\n"):
        lid, links = line.split("-")
        for link in links.split(","):
            lid = int(lid)
            link = int(link)
            grid[lid].add(link)
            grid[link].add(lid)

    return grid


def part1(
    text: str,
) -> int:
    grid = parse(text)
    
    while len(grid) > 1:
        outer_lids = {lid for lid in grid if len(grid[lid])<4}
        for lid in outer_lids:
            grid.pop(lid)

        for lid in grid:
            grid[lid] = grid[lid].difference(outer_lids)
    
    return next(iter(grid.keys()))


def part2(
    text: str,
) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    run(__file__, part1, part2)
