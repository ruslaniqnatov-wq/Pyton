import random

seven = 0
two = 0

for i in range(1000):
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    total = dice1 + dice2

    if total == 7:
        seven += 1

    if total == 2:
        two += 1

print("Всего бросков:", 1000)
print("Сумма 7 выпала:", seven)
print("Сумма 2 выпала:", two)