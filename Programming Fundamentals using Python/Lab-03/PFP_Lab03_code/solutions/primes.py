# Is it prime? Then count the primes below 100.

n = int(input("Number: "))
is_prime = n > 1
for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:              # found a divisor: stop searching
        is_prime = False
        break

if is_prime:
    print(n, "is prime")
else:
    print(n, "is not prime")

# Counting pattern, with a loop inside a loop
count = 0
for k in range(2, 100):
    prime = True
    for d in range(2, int(k ** 0.5) + 1):
        if k % d == 0:
            prime = False
            break
    if prime:
        count += 1
print("Primes below 100:", count)
