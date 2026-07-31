"""Anagram Check
Uses frequency counts so the order of letters does not matter.
"""
from collections import Counter


def is_anagram(left: str, right: str) -> bool:
    normalize = lambda value: Counter(value.replace(" ", "").lower())
    return normalize(left) == normalize(right)


if __name__ == "__main__":
    print(is_anagram("listen", "silent"))
