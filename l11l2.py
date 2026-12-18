words = ["кот", "видит", "кот", "слышит", "кот","спит", "пёс", "видит", "пёс", "спит"]

unique = set(words)

print("Всего слов:", len(words))
print("Разных слов:", len(unique))
print("По алфавиту:", sorted(unique))

search = input("Какое слово ищем? ")

if search in unique:
    print("Есть такое слово")
else:
    print("Нет такого слова")