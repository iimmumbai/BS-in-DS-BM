# Two ways to approximate π with an infinite series
import math

# 1. Madhava–Leibniz: π = 4 (1 − 1/3 + 1/5 − 1/7 + …)
total = 0.0
# TODO: add 1,000 terms. Term k is (-1) ** k / (2 * k + 1)
# TODO: print 4 * total and its error compared with math.pi

# 2. Nilakantha: π = 3 + 4/(2·3·4) − 4/(4·5·6) + 4/(6·7·8) − …
pi = 3.0
sign = 1
n = 2
terms = 0
# TODO: while abs(pi - math.pi) > 1e-9, add sign * 4 / (n * (n+1) * (n+2)),
#       flip the sign, move n on by 2, count the term
# TODO: print how many terms it took
