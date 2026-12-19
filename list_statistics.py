"""Functions for calculating statistics from a list of numbers."""

from statistics import median, multimode


def sum_numbers(numbers):
    """Return the sum of the numbers."""
    return sum(numbers)


def mean(numbers):
    """Return the arithmetic mean of the numbers."""
    if not numbers:
        raise ValueError("The mean of an empty list is undefined.")
    return sum(numbers) / len(numbers)


def median_and_mode(numbers):
    """Return the median and a list of the mode(s)."""
    if not numbers:
        raise ValueError("The median and mode of an empty list are undefined.")
    return median(numbers), multimode(numbers)
