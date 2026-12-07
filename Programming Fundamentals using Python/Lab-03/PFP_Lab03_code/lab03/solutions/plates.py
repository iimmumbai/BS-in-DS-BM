# Vanity Plates: adapted from Harvard CS50P
# Massachusetts rules for a custom number plate.


def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not 2 <= len(s) <= 6:          # rule 1: 2 to 6 characters
        return False
    if not s[:2].isalpha():           # rule 2: starts with two letters
        return False
    if not s.isalnum():               # rule 3: letters and digits only
        return False
    for i in range(len(s)):           # rule 4: digits at the end,
                                      #   and the first digit not 0
        if s[i].isdigit():
            if s[i] == "0":
                return False
            if not s[i:].isdigit():
                return False
            break
    return True


main()
