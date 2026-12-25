# больше не актуально, берите solution.ipynb
import util
import data
import matplotlib.pyplot as plt
from collections import defaultdict

print("Parsing resumes now.")
results = util.concurrent_parse_resumes(data.resumes)


# Тестирование
for i, vacancy in enumerate([vacancy_1, vacancy_2, vacancy_3], 1):
    print(f'{'=' * 55}')
    print(f'Вакансия {i}')
    print('=' * 55)
    result = parse_vacancy(vacancy)
    if result:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    print()