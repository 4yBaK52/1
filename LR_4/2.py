numbers = [12, 45, 78, 23, 56, 89, 34, 67, 90, 11]

even_numbers = [num for num in numbers if num % 2 == 0]
greater_than_50 = [num for num in numbers if num > 50]

print(f"Исходный список: {numbers}")
print(f"Четные числа: {even_numbers}")
print(f"Числа больше 50: {greater_than_50}")
