# Road safety. Test: python -m doctest -v physics/road.py
from units import kmh_to_ms   # TODO A2: this worked in Lab 5. Fix it for the package


def stopping_distance(speed_kmh, reaction_time=1.5,
                      deceleration=7.0):
    """Return the stopping distance (m) from speed_kmh.

    >>> round(stopping_distance(60), 1)
    44.8
    >>> round(stopping_distance(60, reaction_time=0.7), 1)
    31.5
    >>> stopping_distance(0)
    0.0
    >>> stopping_distance(-10)
    Traceback (most recent call last):
    ...
    ValueError: speed cannot be negative, got -10
    """
    if speed_kmh < 0:
        raise ValueError(f"speed cannot be negative, got {speed_kmh}")
    if reaction_time < 0:
        raise ValueError(f"reaction time cannot be negative, got {reaction_time}")
    if deceleration <= 0:
        raise ValueError(f"deceleration must be positive, got {deceleration}")
    speed = kmh_to_ms(speed_kmh)
    reacting = speed * reaction_time
    braking = speed ** 2 / (2 * deceleration)
    return reacting + braking
