from days import d03 as day

EXAMPLE = """\
"""


def test_part1_one_square():
    n = 1
    EXAMPLE ="""\
#...#
.....
.....
.....
#...#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE ="""\
.#..#
.....
.....
.#..#
.....
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE ="""\
#.###
.##.#
##.##
.#.#.
.##.#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE ="""\
.....
.....
.##..
.##..
.....
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

def test_part1_two_squares():
    n = 2
    EXAMPLE ="""\
#..#
.##.
.##.
#..#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE ="""\
#...#
.....
..#.#
.....
#.#.#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE ="""\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE ="""\
.##..
.##.#
.....
#.##.
..##.
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

def test_part1_5_squares():
    n = 5
    EXAMPLE ="""\
#.#.#
.....
#.#.#
.....
#.#.#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

def test_part2():
    assert day.part2(EXAMPLE) == 0  # TODO: example answer
