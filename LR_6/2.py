text = input("Введите произвольный текст: ")
str1, str2 = input("Введите две строки через пробел (что заменить и на что): ").split()
new_text = text.replace(str1, str2)
print(new_text)
