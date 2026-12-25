"""
Задача 2: «Категории»
Метод представления данных: namedtuple.

Каждая запись — Applicant(surname, name, gender, rate_r, rate_m, rate_i, rate_s).
"""
import csv
from collections import namedtuple

FILENAME = "applicants.csv"

# Объявляем тип один раз на уровне модуля - переиспользуется во всех функциях.
Applicant = namedtuple(
    "Applicant",
    ["surname", "name", "gender", "rate_r", "rate_m", "rate_i", "rate_s"]
)


def load_applicants(filename=FILENAME):
    result = []
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            result.append(Applicant(
                row["surname"], row["name"], row["gender"],
                int(row["rate_r"]), int(row["rate_m"]),
                int(row["rate_i"]), int(row["rate_s"]),
            ))
    return result


def classify(a):
    """Возвращает категорию абитуриента."""
    if a.rate_r >= 90 and a.rate_m >= 90 and a.rate_i >= 90:
        return "Отличники"
    if a.rate_r >= 70 and a.rate_m >= 70 and a.rate_i >= 70:
        return "Хорошисты"
    return "Троечники"


def main():
    applicants = load_applicants()

    # Словарь категорий заранее инициализирован пустыми списками,
    # чтобы даже пустая категория попала в вывод (пример требует все три).
    categories = {"Отличники": [], "Хорошисты": [], "Троечники": []}
    for a in applicants:
        categories[classify(a)].append(a)

    for cat in ("Отличники", "Хорошисты", "Троечники"):
        # Сортировка по сумме баллов по убыванию
        items = sorted(categories[cat], key=lambda x: x.rate_s, reverse=True)
        print(f"\n=== {cat} ({len(items)}) ===")
        for a in items:
            print(f"{a.surname} {a.name} - {a.rate_s}")


if __name__ == "__main__":
    main()