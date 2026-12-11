from validation import check_lengths


def area(a, h):
    check_lengths(a, h)
    return a * h / 2


def perimeter(a, b, c):
    check_lengths(a, b, c)
    if a + b < c or a + c < b or b + c < a:
        raise ValueError("Одна сторона больше суммы двух других")
    return a + b + c
