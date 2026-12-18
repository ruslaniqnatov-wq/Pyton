home = (1, 2)
treasure = (4, 6)
points = [(0, 0), (3, 4), (6, 8), (1, 1)]

horizontal = abs(treasure[0] - home[0])
vertical = abs(treasure[1] - home[1])

steps = horizontal + vertical

print("Дом:", home, "Клад:", treasure)
print("Шагов по клеткам:", steps)

furthest = points[0]

for p in points:
    if p[0] + p[1] > furthest[0] + furthest[1]:
        furthest = p

print("Дальше всех от (0, 0):", furthest)