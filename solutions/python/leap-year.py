"""Leap Year
Implements the standard Gregorian leap-year rules.
"""
def is_leap_year(year: int) -> bool:
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


if __name__ == "__main__":
    print(is_leap_year(2024))
