# Vanity Plates: adapted from Harvard CS50P
# Massachusetts rules for a custom number plate.


def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # TODO Rule 1: 2 to 6 characters                      (CS50 ok, H not ok)
    # TODO Rule 2: starts with at least two letters       (50CS not ok)
    # TODO Rule 3: only letters and digits                (PI3.14 not ok)
    # TODO Rule 4: digits only at the end, first digit not 0
    #              (AAA222 ok, AAA22A not ok, CS05 not ok)
    # Return False as soon as a rule fails. If every rule passes:
    return True


main()
