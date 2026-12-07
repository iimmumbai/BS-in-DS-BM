# Marks to grade, with input validation
marks = input("Marks out of 100: ").strip()

if not marks.isdigit():
    print("Please type a whole number.")
elif not 0 <= int(marks) <= 100:
    print("Marks must be between 0 and 100.")
else:
    score = int(marks)
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    print(f"{score} marks: grade {grade}")
