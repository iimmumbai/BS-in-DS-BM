# Linear vs binary search, one million sorted numbers
data = list(range(0, 2_000_000, 2))   # 0, 2, 4, ...
target = 1_999_998                    # the last one

# Linear search: check every item in turn
steps = 0
for item in data:
    steps += 1
    if item == target:
        break
print(f"Linear search: {steps:,} steps")

# Binary search: halve the sorted list every step
low, high = 0, len(data) - 1
steps = 0
# TODO: while low <= high: count the step, look at the middle item,
#       stop if it is the target, else keep only the half that can hold it
print(f"Binary search: {steps} steps")
