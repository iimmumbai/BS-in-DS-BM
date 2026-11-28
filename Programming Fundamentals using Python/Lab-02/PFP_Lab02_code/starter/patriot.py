# The Patriot clock bug, Dhahran, 25 February 1991
# Source: U.S. GAO report IMTEC-92-26
import math

TICK = 0.1           # the clock counts tenths of a second
BITS = 23            # binary digits the register keeps
SCUD_SPEED = 2000    # metres per second, roughly

# Step 1: what the register really stores for 0.1
# Multiply by 2**BITS, throw away the fraction with math.floor, divide back.
stored = ...
error_per_tick = ...
# TODO: print stored with 12 decimal places, and error_per_tick in e-notation

# Step 2: let the battery run for 100 hours
hours = 100
ticks = ...          # TODO: how many tenths of a second in 100 hours?
drift = ...          # TODO: total error after that many ticks
# TODO: print ticks with commas, drift with 4 decimals,
#       and the range-gate shift in metres (drift * SCUD_SPEED)

# Step 3: check your answer against the GAO's 0.3433 s using math.isclose
