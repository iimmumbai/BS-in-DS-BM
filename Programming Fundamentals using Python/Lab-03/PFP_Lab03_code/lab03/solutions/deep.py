# Deep Thought: adapted from Harvard CS50P
# The Answer to Life, the Universe and Everything

answer = input("What is the Answer? ").strip().lower()

if answer in ["42", "forty-two", "forty two"]:
    print("Yes")
else:
    print("No")
