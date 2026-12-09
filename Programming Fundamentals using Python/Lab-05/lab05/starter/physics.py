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
    # TODO 1: guard: mass must be positive (raise ValueError)
    # TODO 2: guard: speed cannot be negative
    # TODO 3: return one half of mass times speed squared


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
    # TODO 4: guards for height and g (copy the messages from the doctests)
    # TODO 5: return the square root of 2 * height / g  (math.sqrt)


def projectile_range(speed, angle, g=G_EARTH):
    """Return the range (m) of a launch at speed (m/s)
    and angle (degrees) on flat ground, with no air drag.

    >>> round(projectile_range(20, 45), 1)
    40.8
    >>> round(projectile_range(20, 0), 1)
    0.0
    TODO 8: add a doctest showing the error for an angle of 120
    """
    # TODO 6: guards for speed, angle (0 to 90) and g
    # TODO 7: return speed² × sin(2 × angle) / g   (math.sin, math.radians)
