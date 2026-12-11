
top = ["Minecraft", "GTASA", "DirtRAlly", "Standoff2", "CALIL"]

print("Мой топ:", top)

game = input("Новая любимая игра: ")
place = int(input("На какое место (1-5)? "))

top.insert(place - 1, game)

removed = top.pop()

print("Выбыла из топа:", removed)
print("Новый топ:", top)
print("Первое место:", top[0])
print("По алфавиту:", sorted(top))
