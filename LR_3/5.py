import string

word_stats = {}
print("Введите текст (пустая строка для завершения):")

while True:
    line = input()
    if line == "":
        break
    
    cleaned_line = line.lower().translate(str.maketrans("", "", string.punctuation))
    words = cleaned_line.split()
    
    for word in words:
        word_stats[word] = word_stats.get(word, 0) + 1

print(f"Статистика слов: {word_stats}")
