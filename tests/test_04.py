import pytest

from days import d04 as day

EXAMPLE = """\
"""


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        ("o?v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("????????", 1),
        ("???", 1),
        ("by??v", 5)
    ],
)
def test_part1(data, expected):
    assert day.part1(data) == expected


def test_part2():
    assert day.part2(EXAMPLE) == 0  # TODO: example answer
