# Take-home 2: two more guarded functions for physics.py
import math

G_EARTH = 9.81


def pendulum_period(length, g=G_EARTH):
    """Return the time (s) of one full swing of a pendulum length metres long.

    >>> round(pendulum_period(1), 2)
    2.01
    >>> round(pendulum_period(1, g=1.62), 2)
    4.94
    >>> pendulum_period(0)
    Traceback (most recent call last):
    ...
    ValueError: length must be positive, got 0
    """
    if length <= 0:
        raise ValueError(f"length must be positive, got {length}")
    if g <= 0:
        raise ValueError(f"g must be positive, got {g}")
    return 2 * math.pi * math.sqrt(length / g)


def impact_speed(height, g=G_EARTH):
    """Return the speed (m/s) of an object dropped from height metres.

    >>> round(impact_speed(73), 1)
    37.8
    >>> impact_speed(0)
    0.0
    >>> impact_speed(-1)
    Traceback (most recent call last):
    ...
    ValueError: height cannot be negative, got -1
    """
    if height < 0:
        raise ValueError(f"height cannot be negative, got {height}")
    if g <= 0:
        raise ValueError(f"g must be positive, got {g}")
    return math.sqrt(2 * g * height)
