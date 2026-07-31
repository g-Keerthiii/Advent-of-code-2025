"""Factorial
Straightforward iterative product for a positive integer.
"""
def factorial(number: int) -> int:
    product = 1
    for value in range(2, number + 1):
        product *= value
    return product


if __name__ == "__main__":
    print(factorial(6))
