# Keep asking until the marks are valid
while True:
    marks = input("Marks out of 100: ").strip()
    if marks.isdigit() and 0 <= int(marks) <= 100:
        break
    print("Try again: a whole number from 0 to 100.")

print(f"Thanks, recorded {marks} marks.")
