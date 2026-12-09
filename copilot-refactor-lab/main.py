def bubble_sort(items):
    """
    Return a sorted copy of the items using the bubble sort algorithm.

    Args:
        items (Iterable): The items to sort.

    Returns:
        list: A new list containing the items in ascending order.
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
    """# sum_of_squares has been simplified

    Calculate and return the sum of the squares of each number.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of the squared values.
    """
    return sum(number * number for number in numbers)
