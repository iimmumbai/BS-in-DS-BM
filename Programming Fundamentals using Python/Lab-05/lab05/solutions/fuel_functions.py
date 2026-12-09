# Take-home 1: Fuel Gauge from Lab 4, rebuilt from two tested functions


def convert(fraction):
    """Turn a fraction like "3/4" into a whole percentage.

    >>> convert("3/4")
    75
    >>> convert("2/3")
    67
    >>> convert("5/4")
    Traceback (most recent call last):
    ...
    ValueError: the top number must not exceed the bottom one, got 5/4
    >>> convert("1/0")
    Traceback (most recent call last):
    ...
    ZeroDivisionError: division by zero
    """
    x, y = fraction.split("/")
    x, y = int(x), int(y)
    ratio = x / y                        # raises ZeroDivisionError when y is 0
    if not 0 <= x <= y:
        raise ValueError(f"the top number must not exceed the bottom one, got {fraction}")
    return round(ratio * 100)


def gauge(percent):
    """Return what the gauge shows for a percentage.

    >>> gauge(1)
    'E'
    >>> gauge(99)
    'F'
    >>> gauge(75)
    '75%'
    """
    if percent <= 1:
        return "E"
    if percent >= 99:
        return "F"
    return f"{percent}%"

