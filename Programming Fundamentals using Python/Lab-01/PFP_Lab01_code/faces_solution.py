# Making Faces: INSTRUCTOR SOLUTION for the take-home (adapted from Harvard CS50P)
# Turn :) into a smiling emoji and :( into a frowning one.

text = input("Say something: ")
print(text.replace(":)", "🙂").replace(":(", "🙁"))
