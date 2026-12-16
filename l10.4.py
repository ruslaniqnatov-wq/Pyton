words = ["код", "программа", "мир", "компьютер", "черепаха", "дом", "Python"]


long_words = []
for w in words:
    if len(w) > 5:
        long_words.append(w)


longest = words[0]
for w in words:
    if len(w) > len(longest):
        longest = w

print(f"Длинные слова: {long_words}")
print(f"Их {len(long_words)} из {len(words)}")
print(f"Самое длинное слово: {longest}")

print("\n--- Проверка ---")
print(f"Через max(): {max(words, key=len)}")
