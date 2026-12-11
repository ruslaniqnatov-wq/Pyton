
room = "garage"
has_battery = False
has_tool = False
has_fuel = False

print("Ты приехал в гараж. Твоя Subaru не заводится.")
print("Нужно найти причину и починить машину.")

while True:

    if room == "garage":
        print("Ты в гараже.")
        print("1. Осмотреть двигатель")
        print("2. Пойти на склад")
        print("3. Пойти к топливному баку")

        choice = input("Выбери действие: ")

        if choice == "1":
            room = "engine"
        elif choice == "2":
            room = "storage"
        elif choice == "3":
            room = "fuel"

    elif room == "storage":
        print("Ты на складе.")
        print("На полке лежат инструменты и аккумулятор.")
        print("1. Взять аккумулятор")
        print("2. Взять инструменты")
        print("3. Вернуться в гараж")

        choice = input("Выбери действие: ")

        if choice == "1":
            has_battery = True
            print("Ты взял аккумулятор.")
        elif choice == "2":
            has_tool = True
            print("Ты взял инструменты.")
        elif choice == "3":
            room = "garage"

    elif room == "fuel":
        print("Ты проверяешь топливный бак.")
        print("Бензина почти нет.")
        print("1. Найти канистру с бензином")
        print("2. Вернуться в гараж")

        choice = input("Выбери действие: ")

        if choice == "1":
            has_fuel = True
            print("Ты залил бензин.")
            room = "garage"
        elif choice == "2":
            room = "garage"

    elif room == "engine":
        print("Ты открыл капот Subaru.")
        print("Нужно проверить двигатель.")

        if has_battery and has_tool and has_fuel:
            print("Ты установил аккумулятор, проверил двигатель и залил бензин.")
            print("1. Попробовать завести машину")
            print("2. Вернуться назад")

            choice = input("Выбери действие: ")

            if choice == "1":
                room = "finish"
            elif choice == "2":
                room = "garage"

        else:
            print("Для ремонта не хватает деталей.")
            print("1. Вернуться в гараж")
            choice = input("Выбери действие: ")
            room = "garage"

    elif room == "finish":
        print("Ты поворачиваешь ключ.")
        print("Двигатель Subaru завёлся!")
        print("Ты успешно починил машину.")
        print("Хорошая концовка.")
        break
