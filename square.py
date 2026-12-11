from validation import check_lengths


def area(a):
    check_lengths(a)
    return a * a


def perimeter(a):
    check_lengths(a)
    return 4 * a
