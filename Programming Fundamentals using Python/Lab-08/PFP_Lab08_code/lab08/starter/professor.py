# Little Professor: ten addition problems at the level the player picks
import random


def main():
    level = get_level()
    score = 0
    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        if ask(x, y):
            score += 1
    print("Score:", score)


def get_level():
    """Ask for a level until it is 1, 2 or 3."""
    # TODO C2: while True: try int(input("Level: ")); on ValueError, continue.
    #          Return the level only if it is 1, 2 or 3.


def generate_integer(level):
    """Return a random whole number with level digits (0 to 9 for level 1).

    >>> all(0 <= generate_integer(1) <= 9 for _ in range(1000))
    True
    >>> all(100 <= generate_integer(3) <= 999 for _ in range(1000))
    True
    >>> generate_integer(4)
    Traceback (most recent call last):
    ...
    ValueError: level must be 1, 2 or 3, got 4
    """
    # TODO C1: guard: level must be 1, 2 or 3 (raise ValueError)
    #          then random.randint between the smallest and largest
    #          number with that many digits (level 1 starts at 0)


def ask(x, y):
    """Three tries at x + y; True if one is right."""
    # TODO C3: up to three tries: right answer? return True.
    #          Wrong, or not a number? print("EEE").
    #          After three misses, print the full sum and return False.


# TODO C4: call main() only when this file is run, not when it is imported
