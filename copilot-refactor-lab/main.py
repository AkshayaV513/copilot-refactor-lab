def bubble_sort(items):
    """Return a sorted copy of an iterable using optimized bubble sort.

    The input iterable is converted to a list, leaving the original sequence
    unchanged. The algorithm tracks the last swap position to reduce the work
    performed in subsequent passes.

    Args:
        items (Iterable): Values that support comparison and can be sorted in
            ascending order.

    Returns:
        list: A new list containing the values in ascending order.

    Time Complexity:
        O(n) in the best case and O(n²) in the average and worst cases.
    """
    # This function has been refactored.
    result = list(items)
    unsorted_end = len(result)

    while unsorted_end > 1:
        last_swap = 0

        for j in range(unsorted_end - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                last_swap = j + 1

        if last_swap == 0:
            break

        unsorted_end = last_swap

    return result


def sum_of_squares(numbers):
    """Calculate the sum of the squares of an iterable of numbers.

    Args:
        numbers (Iterable): Numbers whose squares will be summed.

    Returns:
        Number: The sum of the squared values.
    """
    return sum(number * number for number in numbers)
