# Vanity Plates: adapted from Harvard CS50P
# Massachusetts rules for a custom number plate.


def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Rule 1: 2 to 6 characters
    if not 2 <= len(s) <= 6:
        return False
    # Rule 2: starts with at least two letters
    if not s[:2].isalpha():
        return False
    # Rule 3: only letters and digits, no spaces or punctuation
    if not s.isalnum():
        return False
    # Rule 4: digits only at the end, and the first digit is not 0
    for i in range(len(s)):
        if s[i].isdigit():
            if s[i] == "0":
                return False
            if not s[i:].isdigit():
                return False
            break
    return True


main()
