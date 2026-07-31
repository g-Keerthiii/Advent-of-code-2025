"""Prime Check
Checks divisibility only up to the square root of the input.
"""
from math import isqrt


def is_prime(number: int) -> bool:
    if number < 2:
        return False
    if number in (2, 3):
        return True
    if number % 2 == 0:
        return False
    for divisor in range(3, isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False
    return True


if __name__ == "__main__":
    print(is_prime(97))
