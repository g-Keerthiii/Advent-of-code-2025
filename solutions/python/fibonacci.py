"""Fibonacci Sequence
Iterative version that avoids recursion and stays easy to trace.
"""
def fibonacci(count: int) -> list[int]:
    sequence = []
    first, second = 0, 1
    for _ in range(count):
        sequence.append(first)
        first, second = second, first + second
    return sequence


if __name__ == "__main__":
    print(fibonacci(10))
