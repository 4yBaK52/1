grades = []
grades.append(5)
grades.append(4)
grades.append(3)
grades.append(5)
grades.append(2)

print(f"Текущие оценки: {grades}")

grades.pop(0)
grades.pop()

avg_grade = round(sum(grades) / len(grades), 2)
print(f"Средний балл: {avg_grade}")
print(f"Итоговые оценки: {grades}")
