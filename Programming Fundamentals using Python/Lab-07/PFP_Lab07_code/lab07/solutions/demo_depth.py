# Recursion vs a loop: the same answer, until the input gets large
import sys
from recursion import factorial


def factorial_loop(n):
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


print("Limit:", sys.getrecursionlimit())
print(factorial(20) == factorial_loop(20))
print(len(str(factorial_loop(1500))), "digits")
factorial(1500)
