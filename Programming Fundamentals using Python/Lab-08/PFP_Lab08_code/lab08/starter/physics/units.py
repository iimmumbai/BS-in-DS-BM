# Unit conversions. Test: python -m doctest -v physics/units.py


def kmh_to_ms(speed_kmh):
    """Convert a speed from km/h to m/s.

    >>> kmh_to_ms(72)
    20.0
    >>> kmh_to_ms(0)
    0.0
    """
    return speed_kmh * 1000 / 3600


def ms_to_kmh(speed_ms):
    """Convert a speed from m/s to km/h.

    >>> ms_to_kmh(20)
    72.0
    >>> ms_to_kmh(kmh_to_ms(150))
    150.0
    """
    return speed_ms * 3600 / 1000
