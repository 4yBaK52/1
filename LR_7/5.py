import math

a, op, b = input("Введите число 1, знак и число 2 через пробел: ").split()
a = float(a)
b = float(b)

match op:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "/":
        print(a / b if b != 0 else "Ошибка: деление на ноль")
    case "%":
        print(a % b if b != 0 else "Ошибка: деление на ноль")
    case "//":
        print(a // b if b != 0 else "Ошибка: деление на ноль")
    case "**":
        print(a ** b)
    case "%%":
        print(a * (b / 100))
    case "/**":
        print(math.sqrt(a))
    case _:
        print("Неизвестный знак")
