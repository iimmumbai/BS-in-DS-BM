# map, filter and sorted with lambdas, and the comprehensions that replace them
prices = [499, 1250, 80, 15000, 999]

print(list(map(lambda p: round(p * 1.18), prices)))
print(list(filter(lambda p: p >= 1000, prices)))
print(sorted(prices, key=lambda p: -p))

print([round(p * 1.18) for p in prices])
print([p for p in prices if p >= 1000])
print({p: p >= 1000 for p in prices})
