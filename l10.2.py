days = ["пн", "вт", "ср", "чт", "пт", "сб", "вс"]
temps = [12, 15, 9, 14, 18, 20, 16]


total_temp = 0
for t in temps:
    total_temp += t

avg_temp = total_temp / len(temps)

max_temp = temps[0]
max_index = 0

for i in range(len(temps)):
    if temps[i] > max_temp:
        max_temp = temps[i]
        max_index = i

warm_days = []
for day, temp in zip(days, temps):
    if temp > avg_temp:
        warm_days.append(day)

print(f"Средняя температура: {avg_temp:.1f}")
print(f"Самый тёплый день: {days[max_index]} ({max_temp} градусов)")
print(f"Теплее среднего: {warm_days}")

print(" Проверка ")
print(f"Среднее через sum(): {sum(temps) / len(temps):.1f}")
print(f"Максимум через max(): {max(temps)}")