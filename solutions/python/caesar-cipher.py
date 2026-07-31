"""Caesar Cipher
Shifts letters while leaving punctuation untouched.
"""
def caesar_cipher(text: str, shift: int) -> str:
    result = []
    shift %= 26
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


if __name__ == "__main__":
    print(caesar_cipher("Attack at dawn", 3))
