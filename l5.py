#  1

print(" Контроль ")

height = int(input("Рост: "))
age = int(input("Возраст: "))

if height >= 140 and age >= 10:
    print("Проходи! Держись крепче")
elif height >= 120:
    print("Только вместе со взрослым")
else:
    print("Подрасти ещё немного и приходи")

# 2

print("Таблица умножения ")

number = int(input("Какое число? "))

total = 0

for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")
    total += result

print(f"Сумма всех ответов: {total}")



#  3

print("\n=== FizzBuzz ===")

for n in range(1, 31):
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)


#  4

print("Високосные годы ")

count = 0

for year in range(1890, 1911):
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(year)
        count += 1

print(f"Всего високосных: {count}")

