from random import randint

print("=== CRM система Ларька 'Фруктовый Рай' ===")

counter = {
    "Яблоки": {"max": 20, "current": 10},
    "Бананы": {"max": 15, "current": 8},
    "Арбузы": {"max": 10, "current": 5}
}

store = {
    "Яблоки": {"max": 50, "current": 20},
    "Бананы": {"max": 40, "current": 15},
    "Арбузы": {"max": 30, "current": 10}
}

price = {
    "Яблоки": {"sale_price": 50, "purchase price": 30},
    "Бананы": {"sale_price": 70, "purchase price": 45},
    "Арбузы": {"sale_price": 150, "purchase price": 90}
}

money = 1000
day = 1

while day <= 10:
    print(f"\n--- ДЕНЬ {day} из 10 | Баланс: {money} руб. ---")
    
    # Ежедневное колебание цен
    for fruit in price:
        price[fruit]["sale_price"] = max(10, price[fruit]["sale_price"] + randint(-5, 10))
        price[fruit]["purchase price"] = max(5, price[fruit]["purchase price"] + randint(-5, 5))
        
    while True:
        print("\nСостояние ларька:")
        for f in counter:
            print(f"{f}: на прилавке {counter[f]['current']}/{counter[f]['max']}, "
                  f"на складе {store[f]['current']}/{store[f]['max']} | "
                  f"Продажа: {price[f]['sale_price']}р, Закупка: {price[f]['purchase price']}р")
            
        print("\nДействия: 1 - Переложить на прилавок | 2 - Закупить на склад | 3 - Торговать и завершить день")
        cmd = input("Выберите действие: ")
        
        if cmd == "1":
            f = input("Введите название фрукта (Яблоки/Бананы/Арбузы): ").capitalize()
            if f in counter:
                amt = int(input("Сколько переложить? "))
                space_left = counter[f]["max"] - counter[f]["current"]
                if amt <= store[f]["current"] and amt <= space_left and amt > 0:
                    store[f]["current"] -= amt
                    counter[f]["current"] += amt
                    print("Товар выложен на прилавок.")
                else:
                    print("Недостаточно товара на складе или нет места на прилавке.")
            else:
                print("Такого фрукта нет.")
                
        elif cmd == "2":
            f = input("Введите название фрукта (Яблоки/Бананы/Арбузы): ").capitalize()
            if f in store:
                amt = int(input("Сколько закупить? "))
                cost = amt * price[f]["purchase price"]
                space_left = store[f]["max"] - store[f]["current"]
                if amt > 0 and amt <= space_left and money >= cost:
                    money -= cost
                    store[f]["current"] += amt
                    print(f"Закуплено {amt} шт. за {cost} руб.")
                else:
                    print("Не хватает денег или места на складе.")
            else:
                print("Такого фрукта нет.")
                
        elif cmd == "3":
            # Симуляция продаж за день
            daily_income = 0
            for f in counter:
                if counter[f]["current"] > 0 and randint(1, 100) <= 75:
                    sold = randint(1, counter[f]["current"])
                    counter[f]["current"] -= sold
                    earned = sold * price[f]["sale_price"]
                    daily_income += earned
                    print(f"Продано {sold} шт. ({f}) на сумму {earned} руб.")
            money += daily_income
            
            # Набег Ашота с шансом 20%
            if randint(1, 100) <= 20:
                target = "Арбузы" if counter["Арбузы"]["current"] > 0 else list(counter.keys())[randint(0, 2)]
                if counter[target]["current"] > 0:
                    steal_percent = randint(50, 100) / 100
                    stolen = max(1, int(counter[target]["current"] * steal_percent))
                    counter[target]["current"] -= stolen
                    print(f"ТРЕВОГА! Подлый Ашот Похититель Арбузов украл с прилавка {stolen} шт. ({target})!")
            break
        else:
            print("Неизвестная команда.")

    if money <= 0:
        print("\nУ вас кончились деньги! Придётся закрыть бизнес и уехать обратно на арбузные плантации.")
        break
        
    day += 1

if day > 10 and money > 0:
    print(f"\nПОБЕДА! Вы продержались 10 дней, полиция поймала Ашота! Итоговый капитал: {money} руб.")
