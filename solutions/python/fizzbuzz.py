"""FizzBuzz
Classic divisibility kata with a compact loop.
"""
def fizzbuzz(limit: int) -> list[str]:
    output = []
    for value in range(1, limit + 1):
        token = ""
        if value % 3 == 0:
            token += "Fizz"
        if value % 5 == 0:
            token += "Buzz"
        output.append(token or str(value))
    return output


if __name__ == "__main__":
    print(fizzbuzz(20))
