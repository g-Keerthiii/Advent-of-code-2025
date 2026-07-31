"""Palindrome Check
Normalizes the text before comparing it to its reverse.
"""
import re


def is_palindrome(text: str) -> bool:
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    print(is_palindrome("Never odd or even"))
