# The Patriot clock bug, Dhahran, 25 February 1991
# Source: U.S. GAO report IMTEC-92-26
import math

TICK = 0.1           # the clock counts tenths of a second
BITS = 23            # binary digits the register keeps
SCUD_SPEED = 2000    # metres per second, roughly

# Step 1: what the register really stores for 0.1
stored = math.floor(TICK * 2 ** BITS) / 2 ** BITS
error_per_tick = TICK - stored
print(f"0.1 is stored as   {stored:.12f}")
print(f"Error per tick     {error_per_tick:.2e} s")

# Step 2: let the battery run for 100 hours
hours = 100
ticks = hours * 60 * 60 * 10
drift = ticks * error_per_tick
print(f"Ticks in {hours} h     {ticks:,}")
print(f"Clock drift        {drift:.4f} s")
print(f"Range-gate shift   {drift * SCUD_SPEED:.0f} m")

# Step 3: check against the GAO's figure
print("Matches GAO?", math.isclose(drift, 0.3433, abs_tol=0.0001))
