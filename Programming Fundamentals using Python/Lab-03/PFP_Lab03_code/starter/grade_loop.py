# Keep asking until the marks are valid
while True:
    marks = input("Marks out of 100: ").strip()
    # TODO: if marks is a whole number from 0 to 100, break out of the loop
    print("Try again: a whole number from 0 to 100.")

print(f"Thanks, recorded {marks} marks.")
