import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([2, 1, 2, 1], [1, 1, 2, 2]),
        ([-3, 0, -1, 5], [-3, -1, 0, 5]),
        ([], []),
        ([42], [42]),
        ((3, 1, 2), [1, 2, 3]),
    ],
)
def test_bubble_sort(items, expected):
    assert bubble_sort(items) == expected


def test_bubble_sort_does_not_modify_original_list():
    items = [3, 1, 2]

    assert bubble_sort(items) == [1, 2, 3]
    assert items == [3, 1, 2]


def test_bubble_sort_accepts_generator():
    assert bubble_sort(value for value in [5, 3, 4]) == [3, 4, 5]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, 3], 13),
        ([], 0),
        ([2.5, 1.5], 8.5),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == pytest.approx(expected)


def test_sum_of_squares_accepts_generator():
    assert sum_of_squares(value for value in range(4)) == 14
