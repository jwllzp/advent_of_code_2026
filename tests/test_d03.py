from days import d03 as day

EXAMPLE = """\
"""


def test_part1_one_square():
    n = 1
    EXAMPLE = """\
#...#
.....
.....
.....
#...#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
.#..#
.....
.....
.#..#
.....
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
.....
.....
.##..
.##..
.....
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer


def test_part1_two_squares():
    n = 2
    EXAMPLE = """\
#..#
.##.
.##.
#..#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
#...#
.....
..#.#
.....
#.#.#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
.##..
.##.#
.....
#.##.
..##.
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer


def test_part1_five_squares():
    n = 5
    EXAMPLE = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""
    assert day.part1(EXAMPLE) == n  # TODO: example answer


def test_part2_one_square():
    n = 1
    EXAMPLE = """\
#...#
.....
.....
.....
#...#
    """
    assert day.part2(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
.#...
....#
.....
#....
...#.
    """
    assert day.part2(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
....#..
.......
#......
.......
......#
.......
..#....
    """
    assert day.part2(EXAMPLE) == n  # TODO: example answer


def test_part2_six_squares():
    n = 6
    EXAMPLE = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
    """
    assert day.part2(EXAMPLE) == n  # TODO: example answer

    EXAMPLE = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
    """
    assert day.part2(EXAMPLE) == n  # TODO: example answer


def test_part2_five_squares():
    n = 5
    EXAMPLE = """\
#.###
.##.#
##.##
.#.#.
.##.#
    """
    assert day.part2(EXAMPLE) == n  # TODO: example answer


def test_part2_196_squares():
    n = 196
    EXAMPLE = """\
#######
#######
#######
#######
#######
#######
#######
    """
    assert day.part2(EXAMPLE) == n  # TODO: example answer
