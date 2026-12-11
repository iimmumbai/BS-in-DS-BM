# Functions are values: name them, pass them, store them


def double(x):
    return x * 2


def apply_twice(f, x):
    return f(f(x))


twice = double  # a second name: no call
print(twice(5))
print(apply_twice(double, 5))  # pass it in
print(apply_twice(lambda x: x + 3, 5))

steps = [double, lambda x: x - 1, str]
value = 7
for step in steps:  # a list of functions
    value = step(value)
print(repr(value))
