# Take-home 1 (instructor solution): when must it reboot?
import math

LIMIT = 0.0687    # drift (s) where tracking fails: GAO, ~20 h

for bits in [23, 31]:
    stored = math.floor(0.1 * 2 ** bits) / 2 ** bits
    error_per_tick = 0.1 - stored
    max_hours = LIMIT / (36_000 * error_per_tick)
    print(f"{bits} bits after the point: reboot every {max_hours:,.1f} hours")
