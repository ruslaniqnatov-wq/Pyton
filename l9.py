
shopping = []

print("Команды: добавить, удалить, показать, выход")

while True:
    command = input("> ").lower()

    if command == "добавить":
        product = input("Что купить? ")
        shopping.append(product)
        print("Товар добавлен.")

    elif command == "удалить":
        product = input("Что вычеркнуть? ")

        if product in shopping:
            shopping.remove(product)
            print("Товар удалён.")
        else:
            print("Такого нет в списке.")

    elif command == "показать":
        print("Купить:", shopping, "(всего", len(shopping), ")")

    elif command == "выход":
        print("Удачных покупок!")
        break

    else:
        print("Неизвестная команда.")
