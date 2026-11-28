# Nutrition Facts: adapted from Harvard CS50P
# Calories per portion (U.S. FDA fruit poster)

calories = {
    "apple": 130,
    "banana": 110,
    "grapes": 90,
    "orange": 80,
    "pear": 100,
    "watermelon": 80,
}

item = input("Item: ").strip().lower()
print("Calories:", calories.get(item, "not on the list"))
