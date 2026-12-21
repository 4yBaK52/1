fruits = {
    "яблок": 5,
    "банана": 3,
    "апельсинов": 10,
    "арбуза": 33
}

for fruit, count in fruits.items():
    print(f"За прилавком есть {count} {fruit}")

fruits["яблок"] -= 2
fruits["арбуза"] = 0

print("\nПосле событий дня и ночи:")
for fruit, count in fruits.items():
    print(f"За прилавком осталось {count} {fruit}")
