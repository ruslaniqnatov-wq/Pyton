years = int(input("Сколько вам лет: "))

if years < 0 or years > 120:
    print("Так не бывает!")
else:
    days = years * 365 + (years // 4)
    hours = days * 24
    minutes = hours * 60

    print(f"Вы прожили примерно:")
    print(f"Дней: {days}")
    print(f"Часов: {hours}")
    print(f"Минут: {minutes}")