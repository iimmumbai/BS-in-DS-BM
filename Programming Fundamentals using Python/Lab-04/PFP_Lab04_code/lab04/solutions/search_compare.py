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
while low <= high:
    steps += 1
    mid = (low + high) // 2
    if data[mid] == target:
        break
    elif data[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print(f"Binary search: {steps} steps")
