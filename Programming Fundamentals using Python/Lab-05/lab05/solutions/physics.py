# A guarded physics library. Test it with: python -m doctest -v physics.py
import math

G_EARTH = 9.81   # gravity at Earth's surface, m/s²


def kinetic_energy(mass, speed):
    """Return the kinetic energy (J) of mass (kg) at speed (m/s).

    >>> kinetic_energy(2, 3)
    9.0
    >>> kinetic_energy(1000, 0)
    0.0
    >>> kinetic_energy(-2, 3)
    Traceback (most recent call last):
    ...
    ValueError: mass must be positive, got -2
    """
    if mass <= 0:
        raise ValueError(f"mass must be positive, got {mass}")
    if speed < 0:
        raise ValueError(f"speed cannot be negative, got {speed}")
    return 0.5 * mass * speed ** 2


def free_fall_time(height, g=G_EARTH):
    """Return the time (s) to fall height metres, starting at rest.

    >>> round(free_fall_time(73), 2)      # top of the Qutub Minar
    3.86
    >>> round(free_fall_time(73, g=1.62), 2)   # on the Moon
    9.49
    >>> free_fall_time(-5)
    Traceback (most recent call last):
    ...
    ValueError: height cannot be negative, got -5
    """
    if height < 0:
        raise ValueError(f"height cannot be negative, got {height}")
    if g <= 0:
        raise ValueError(f"g must be positive, got {g}")
    return math.sqrt(2 * height / g)


def projectile_range(speed, angle, g=G_EARTH):
    """Return the range (m) of a launch at speed (m/s)
    and angle (degrees) on flat ground, with no air drag.

    >>> round(projectile_range(20, 45), 1)
    40.8
    >>> round(projectile_range(20, 0), 1)
    0.0
    >>> projectile_range(20, 120)
    Traceback (most recent call last):
    ...
    ValueError: angle must be between 0 and 90 degrees, got 120
    """
    if speed < 0:
        raise ValueError(f"speed cannot be negative, got {speed}")
    if not 0 <= angle <= 90:
        raise ValueError(f"angle must be between 0 and 90 degrees, got {angle}")
    if g <= 0:
        raise ValueError(f"g must be positive, got {g}")
    return speed ** 2 * math.sin(math.radians(2 * angle)) / g
