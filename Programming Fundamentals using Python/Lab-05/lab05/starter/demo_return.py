# print shows a value; return hands it back to the caller

def area_print(length, width):
    print(length * width)


def area_return(length, width):
    return length * width


a = area_print(4, 5)
b = area_return(4, 5)
print("a is", a)
print("b is", b)
