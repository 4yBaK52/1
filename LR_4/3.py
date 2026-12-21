tasks = []

while True:
    print("\n1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную (удалить)")
    print("4 - Выйти")
    
    choice = input("Выберите действие: ")
    
    if choice == "1":
        if not tasks:
            print("Список задач пуст.")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
                
    elif choice == "2":
        task = input("Введите описание задачи: ")
        tasks.append(task)
        print("Задача добавлена!")
        
    elif choice == "3":
        if not tasks:
            print("Список задач пуст.")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            num = int(input("Какую задачу выполнили? "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f'Задача "{removed}" удалена!')
            else:
                print("Неверный номер задачи.")
                
    elif choice == "4":
        break
    else:
        print("Неверная команда.")
