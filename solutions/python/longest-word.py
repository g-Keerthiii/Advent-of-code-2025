"""Longest Word
Finds the longest token after stripping punctuation.
"""
import re


def longest_word(sentence: str) -> str:
    words = re.findall(r"[a-zA-Z0-9']+", sentence)
    return max(words, key=len, default="")


if __name__ == "__main__":
    print(longest_word("The quick brown fox jumps over the lazy dog"))
