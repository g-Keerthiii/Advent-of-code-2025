"""Valid Parentheses
Tracks open brackets with a simple stack.
"""
def valid_parentheses(text: str) -> bool:
    pairs = {
        ")": "(",
        "]": "[",
        "}": "{",
    }
    stack = []
    for char in text:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


if __name__ == "__main__":
    print(valid_parentheses("([]){}"))
