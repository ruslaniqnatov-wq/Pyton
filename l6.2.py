import turtle

t = turtle.Turtle()

n = int(input("Сколько углов? "))
length = int(input("Длина стороны: "))
color = input("Цвет заливки (по-английски): ")

if n < 3:
    print("Фигуру не сложить")
else:
    angle = 360 / n

    print("Каждый поворот:", angle, "градусов")

    t.fillcolor(color)
    t.begin_fill()

    for i in range(n):
        t.forward(length)
        t.left(angle)

    t.end_fill()

    t.hideturtle()

turtle.done()