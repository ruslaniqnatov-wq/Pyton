
# 1

print("ЗАДАНИЕ 1. Приветствие")

name = input("Как тебя зовут? ")
print(f"Привет, {name}!")

print()


# 2

print("ЗАДАНИЕ 2. Анкета героя")

name = input("Как тебя зовут? ")
age = int(input("Сколько тебе лет? "))
game = input("Любимая игра? ")

print("=" * 30)
print(f"Герой: {name}")
print(f"Букв в имени: {len(name)}")
print(f"Возраст через 10 лет: {age + 10}")
print(f"Любимая игра: {game}")
print(f"Имя наоборот: {name[::-1]}")
print("=" * 30)

print()


#  3

print("ЗАДАНИЕ 3. Космический вес")

weight = float(input("Твой вес на Земле, кг: "))

print(f"На Луне: {round(weight * 0.165, 1)} кг")
print(f"На Марсе: {round(weight * 0.38, 1)} кг")
print(f"На Юпитере: {round(weight * 2.53, 1)} кг")

print()


# 4
print("ЗАДАНИЕ 4. Доктор типов")

name = input("Как тебя зовут? ")

age = int(input("Сколько тебе лет? "))


height = float(input("Рост в метрах, например 1.45: "))


print(f"Привет, {name}!")


print("Через год тебе будет " + str(age + 1))


print("Твой рост в сантиметрах: " + str(round(height * 100)))

print()


# БОНУС.

print("БОНУС. Число-перевёртыш")

number = input("Трёхзначное число: ")

reversed_number = number[::-1]

result = int(number) + int(reversed_number)

print(f"{number} + {reversed_number} = {result}")
