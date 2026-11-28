# Reproduce Appendix II of the GAO report
import math

stored = math.floor(0.1 * 2 ** 23) / 2 ** 23
error_per_tick = 0.1 - stored

print(" Hours   Drift (s)   Shift (m)")
for hours in [1, 8, 20, 48, 72, 100]:
    drift = hours * 36_000 * error_per_tick
    shift = drift * 2000
    print(f"{hours:>6} {drift:>11.4f} {shift:>11.0f}")
