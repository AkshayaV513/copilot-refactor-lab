import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([], []),
        ([1], [1]),
        ([2, 2, 1, 2], [1, 2, 2, 2]),
        ((3, 1, 2), [1, 2, 3]),
    ],
)
def test_bubble_sort(items, expected):
    assert bubble_sort(items) == expected


def test_bubble_sort_does_not_modify_original_list():
    items = [3, 1, 2]

    bubble_sort(items)

    assert items == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([5], 25),
        ((-2, 3), 13),
        ([1.5, 2.0], 6.25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == pytest.approx(expected)
