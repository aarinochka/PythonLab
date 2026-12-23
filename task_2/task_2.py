import numpy as np

subjects = ["Математический анализ", "Python", "Оптика", "Java"]
students = [
    "Азарчик",
    "Аптыкаева",
    "Банчук",
    "Бардышев",
    "Глебко",
    "Гурский",
    "Есеневиич",
    "Кивель",
    "Комалов",
    "Коровайко",
    "Лопухов",
    "Макуркин",
    "Мадаховский",
    "Маляревич",
    "Марко",
    "Мацкевич",
    "Мирчук",
    "Мурков",
    "Пахомов",
    "Радьков",
    "Станчик",
    "Тихонова",
]

grades = np.random.randint(4, 11, size=(len(students), len(subjects)))
student_avg = grades.mean(axis=1)

print("Таблица оценок:")
print("Предметы:", subjects)
for i in range(len(students)):
    print(f"{students[i]}: ", end="")
    for j in range(len(subjects)):
        print(grades[i][j], end=", ")
    print(f"Средний балл: {student_avg[i]}")


best = np.argsort(student_avg)[-3:][::-1]
worst = np.argsort(student_avg)[:3]

print("\nЛучшие:")
for i in best:
    print(f"{students[i]}: {student_avg[i]:.2f}")

print("\nХудшие:")
for i in worst:
    print(f"{students[i]}: {student_avg[i]:.2f}")

subject_avg = grades.mean(axis=0)

print("\nСредний балл по предметам:")
for subj, avg in zip(subjects, subject_avg):
    print(f"{subj}: {avg:.2f}")

easiest = np.argmax(subject_avg)
hardest = np.argmin(subject_avg)

print(f"\nСамая простая: {subjects[easiest]} ({subject_avg[easiest]:.2f})")
print(f"Самая сложная: {subjects[hardest]} ({subject_avg[hardest]:.2f})")

fund = 6000
eligible = student_avg >= 6.0
idx = np.where(eligible)[0]

if len(idx) > 0:
    weights = student_avg[idx]
    total = weights.sum()
    money = (weights / total) * fund

    print(f"\nСтипендии (фонд {fund} руб.):")
    for i, m in zip(idx, money):
        print(f"{students[i]} ({student_avg[i]:.2f}): {m:.2f} руб.")
else:
    print("\nНет студентов для стипендии.")
