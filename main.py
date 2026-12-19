import util
import data
import matplotlib.pyplot as plt
from collections import defaultdict

print("Parsing resumes now.")
results = util.concurrent_parse_resumes(data.resumes)

for r in results:
    salary = f"{r['salary_from']:,}".replace(',', ' ') + ' rub.' if r.get('salary_from') else 'not defined'
    print(f"• {r['name']} | {r['target_position']} | experience {r['experience_years']} y. | wanted income: {salary} | workplace: {r['work_format']}")

# Задание 1: удалёнщики с опытом 4+ лет
# TODO: напишите list comprehension или цикл
goodboys = [p['name'] for p in results if p['experience_years'] >= 4 and p['work_format'] == 'remote']
print()
print("удалёнщики с опытом 4+ лет: ")
print(goodboys)

# Задание 2: зарплатные ожидания <= 230 000 (или не указаны)
# TODO:
goodboys = [p['name'] for p in results if p['salary_from'] is None or int(p['salary_from']) <= 230000]
print("зарплатные ожидания <= 230 000 (или не указаны):")
print(goodboys)

# Задание 3: кандидаты с Python в навыках
# Подсказка: используйте any() или проверку 'Python' in r['skills']
# TODO:
goodboys = [p['name'] for p in results if "python" in str.lower(str(p['skills']))]
print()
print("кандидаты с Python в навыках:")
print(goodboys)

# Задание 4: топ-3 по опыту
# Подсказка: sorted(..., key=..., reverse=True)[:3]
# TODO:
goodboys = sorted(results, key=lambda x: x['experience_years'], reverse=True)[:3]
goodboys = [p['name'] for p in goodboys]
print()
print("топ-3 по опыту:")
print(goodboys)

# Задание 5: статистика зарплат
# Подсказка: сначала соберите список salary_from тех, у кого он не None
# TODO:

# ...Так давайте сразу график зафигачим
goodboys = [r for r in results if r['salary_from'] is not None]
salaries = []
for r in goodboys:
    salaries.append(int(r['salary_from']))
print(f"Средняя ожидаемая ЗП: {sum(salaries) / len(salaries)}")

# Выбираем категорию для группировки
options = {
    "1": "work_format",
    "2": "target_position",
    "3": "experience_years"
}

print("\nГруппировать зарплаты по:")
print("1. Формат работы")
print("2. Желаемая должность")
print("3. Опыт работы")

choice = input("Выбор: ")

category_key = options.get(choice)

if category_key is None:
    print("Некорректный выбор.")
else:
    groups = defaultdict(list)

    # Распределяем зарплаты по категориям
    for r in results:
        salary = r.get("salary_from")

        if salary is None:
            continue

        category = r.get(category_key)

        if category is None:
            category = "Не указано"

        groups[str(category)].append(int(salary))

    # Рассчитываем среднюю зарплату в каждой категории
    averages = {
        category: sum(salaries) / len(salaries)
        for category, salaries in groups.items()
    }

    if averages:
        plt.figure(figsize=(10, 5))
        plt.bar(averages.keys(), averages.values())

        plt.xlabel(category_key)
        plt.ylabel("Средняя зарплата (₽)")
        plt.title("Средняя зарплата по категориям")

        plt.xticks(rotation=20, ha="right")
        plt.tight_layout()
        plt.show()
    else:
        print("Нет данных для построения графика.")