password = input("Придумайте пароль: ")
confirm = input("Подтвердите пароль: ")

if password == confirm:
    login_pass = input("Авторизация. Введите пароль: ")
    if login_pass == password:
        print("Access")
    else:
        print("Denied")
else:
    print("Пароли не совпадают")
