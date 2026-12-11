import turtle

t = turtle.Turtle()
t.speed(5)

# Стены
t.penup()
t.goto(-100, -100)
t.pendown()

for i in range(4):
    t.forward(200)
    t.left(90)

# Крыша
t.penup()
t.goto(-100, 100)
t.pendown()

t.goto(0, 200)
t.goto(100, 100)

# Дверь
t.penup()
t.goto(-25, -100)
t.pendown()

for i in range(2):
    t.forward(50)
    t.left(90)
    t.forward(90)
    t.left(90)

# Окно
t.penup()
t.goto(35, 20)
t.pendown()

for i in range(4):
    t.forward(50)
    t.left(90)

# Крестик на окне
t.goto(60, 20)
t.goto(60, 70)

t.penup()
t.goto(35, 45)
t.pendown()
t.goto(85, 45)



turtle.done()