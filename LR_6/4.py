text = input("Введите произвольный текст: ")
start, end = map(int, input("Введите начальный и конечный номера символов через пробел: ").split())
print(text[start - 1:end])
