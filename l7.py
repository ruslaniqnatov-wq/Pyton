import turtle as t

y = 150

for i in range(3):
    if i == 0:
        t.color("#B500E2")
    elif i == 1:
        t.color("#EF3340")
    else:
        t.color("#2F849E")

    t.penup()
    t.goto(-300, y)
    t.pendown()
    t.begin_fill()

    for k in range(2):
        t.forward(600)
        t.right(90)
        t.forward(100)
        t.right(90)

    t.end_fill()
    y -= 100