import math


def check_lengths(*lengths):
    for length in lengths:
        if type(length) not in (int, float):
            raise TypeError("Длина должна быть числом")
        if isinstance(length, float) and not math.isfinite(length):
            raise ValueError("Длина должна быть конечной")
        if length < 0:
            raise ValueError("Длина должна быть неотрицательной")
