"""Flatten List
Recursively flattens nested lists without extra dependencies.
"""
def flatten(values):
    flat = []
    for value in values:
        if isinstance(value, list):
            flat.extend(flatten(value))
        else:
            flat.append(value)
    return flat


if __name__ == "__main__":
    print(flatten([1, [2, [3, 4]], 5]))
