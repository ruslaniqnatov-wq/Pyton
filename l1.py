#1

name="Бублик"
food=67
fun=67
energy=67

print("Питомец:", name)
print("Еда:    ", "#" * food)
print("Радость:", "#" * fun)
print("Энергия:", "#" * energy)

#1.1
print("Поиграли в мяч!")
fun += 3
energy -= 2
food -= 1

#1.2
print("Покормили питомца!")
food += 4

print("Еда:    ", "#" * food)
print("Радость:", "#" * fun)
print("Энергия:", "#" * energy)

#1.3
print("Питомец поспал!")
energy += 5

print("Еда:    ", "#" * food)
print("Радость:", "#" * fun)
print("Энергия:", "#" * energy)

#2

pizza = 12
cola = 2
pizza_count = 2
cola_count = 3
total = pizza * pizza_count + cola * cola_count
print("=" * 26)
print("   ПИЦЦЕРИЯ PYTHON")
print("=" * 26)
print("Пицца x", pizza_count, "=", pizza * pizza_count, "AZN", sep="")
print("Кола  x", cola_count, "=", cola * cola_count, "AZN", sep="")
print("-" * 26)
print("Итого:", total, "AZN")
total -= 5
print("Купон: -5 AZN")
print("К оплате:", total, "AZN")
print("=" * 26)

#3

cup1, cup2, cup3 = "пусто", "Монетка", "пусто"

print("Начало:")
print(cup1, cup2, cup3, sep=" | ")

#  меняем стаканчики 1 и 2
cup1, cup2 = cup2, cup1
print("Ход 1:")
print(cup1, cup2, cup3, sep=" | ")

#  меняем стаканчики 2 и 3
cup2, cup3 = cup3, cup2
print("Ход 2:")
print(cup1, cup2, cup3, sep=" | ")

#  меняем стаканчики 1 и 3
cup1, cup3 = cup3, cup1
print("Ход 3:")
print(cup1, cup2, cup3, sep=" | ")





