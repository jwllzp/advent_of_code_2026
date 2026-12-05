import pytest

from days import d04 as day

EXAMPLE = """\
"""


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        ("??v???y", 5),  # TODO: example 1 + answer
        ("??bg?v??", 4),  # TODO: example 1 + answer
        ("??b?????", 1),  # TODO: example 1 + answer
        ("????????", 1),  # TODO: example 1 + answer
        ("???", 1),  # TODO: example 1 + answer
    ],
)
def test_part1(data, expected):
    assert day.part1(data) == expected


def test_part2():
    assert day.part2(EXAMPLE) == 0  # TODO: example answer
