# Stopping distance of a car, written test-first
from units import kmh_to_ms


def stopping_distance(speed_kmh, reaction_time=1.5,
                      deceleration=7.0):
    """Return the stopping distance (m) from speed_kmh.

    TODO 1: write doctests FIRST, then run them and watch them fail:
      - 60 km/h with the defaults (work it out by hand: about 44.8 m)
      - 0 km/h
      - a negative speed raises ValueError
    """
    # TODO 2: guards for speed, reaction_time and deceleration
    # TODO 3: convert to m/s, then return reacting + braking
    #         reacting = speed × reaction_time
    #         braking  = speed² / (2 × deceleration)
