"""Reverse Words
Reverses the word order while keeping each word intact.
"""
def reverse_words(sentence: str) -> str:
    return " ".join(reversed(sentence.split()))


if __name__ == "__main__":
    print(reverse_words("one two three"))
