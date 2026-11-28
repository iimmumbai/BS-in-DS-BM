# Does Python's own 64-bit float drift too?
ticks = 100 * 60 * 60 * 10        # 100 hours of tenths

total = 0.0
for _ in range(ticks):
    total += 0.1          # 3.6 million additions

print(f"Add 0.1 every tick:  {total:.10f}")
print(f"Count ticks, then /10: {ticks / 10:.10f}")
print(f"Difference:          {total - ticks / 10:.2e} s")
