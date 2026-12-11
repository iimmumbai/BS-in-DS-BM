# Minutes Old: how many minutes old are you, in words?
import sys
from datetime import date

import inflect

p = inflect.engine()   # the name the inflect docs use


def main():
    try:
        birth = date.fromisoformat(input("Birth date: "))
    except ValueError:
        sys.exit("Invalid date")
    print(in_words(minutes_between(birth, date.today())))


def minutes_between(start, end):
    """Return the minutes between two dates.

    >>> minutes_between(date(2025, 12, 16), date(2026, 12, 16))
    525600
    >>> minutes_between(date(2023, 12, 16), date(2024, 12, 16))  # leap year
    527040
    """
    # TODO D1: subtract the dates, take .days, convert to minutes


def in_words(minutes):
    """Return minutes written out in words.

    >>> in_words(525600)
    'Five hundred twenty-five thousand, six hundred minutes'
    >>> in_words(1)
    'One minutes'
    """
    # TODO D2: p.number_to_words(minutes, andword=""), capitalised,
    #          followed by " minutes"


if __name__ == "__main__":
    main()
