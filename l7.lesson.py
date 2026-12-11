a = float(input("1 число: "))
calil = input("Знак (+ - * / // % ): ")
b = float(input("2 число: "))

if calil == "+":
    print("Ответ:", round(a + b, 2))
elif calil == "-":
    print("Ответ:", round(a - b, 2))
elif calil == "*":
    print("Oтвет:", round(a * b, 2))
elif calil == "/" :
    if b == 0:
        print(" на ноль делить нельзя")
    elif calil == "/":
        print("oтвет:", round(a / b, 2))
    elif calil == "//":
        print("oтвет:", round(a // b, 2))
    elif calil == "%":
        print("Ответ:", round(a % b, 2))
else:
    print(" только: + - * / // % **")