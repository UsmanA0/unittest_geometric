import math

from validation import check_lengths


def area(r):
    check_lengths(r)
    return math.pi * r * r


def perimeter(r):
    check_lengths(r)
    return 2 * math.pi * r

