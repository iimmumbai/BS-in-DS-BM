# Re-prompt until the input is a whole number from 0 to 100

while True:
    try:
        marks = int(input("Marks out of 100: "))
    except ValueError:
        print("That is not a whole number. Try again.")
        continue
    if 0 <= marks <= 100:
        break
    print("Marks must be between 0 and 100.")

print(f"Recorded {marks} marks.")
