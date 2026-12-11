from validation import check_lengths


def area(a, b):
    check_lengths(a, b)
    return a * b


def perimeter(a, b):
    check_lengths(a, b)
    return (2 * a) + (2 * b)

