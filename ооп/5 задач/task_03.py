"""
Задача 3: «Поиск по фамилии»
Метод представления данных: dataclass.

Пользователь вводит часть фамилии; программа находит всех,
чьи фамилии начинаются с введённой строки (без учёта регистра),
и сортирует их по сумме баллов по убыванию.
"""
import csv
from dataclasses import dataclass

FILENAME = "applicants.csv"


@dataclass
class Applicant:
    surname: str
    name: str
    gender: str
    rate_r: int
    rate_m: int
    rate_i: int
    rate_s: int


def load_applicants(filename=FILENAME):
    result = []
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            result.append(Applicant(
                surname=row["surname"],
                name=row["name"],
                gender=row["gender"],
                rate_r=int(row["rate_r"]),
                rate_m=int(row["rate_m"]),
                rate_i=int(row["rate_i"]),
                rate_s=int(row["rate_s"]),
            ))
    return result


def main():
    applicants = load_applicants()

    query = input("Введите фамилию (или её часть): ").strip().lower()
    if not query:
        print("Пустой запрос.")
        return

    # startswith — поиск по начальным буквам, как требует условие
    # («Абак» → Абакумов, Абакумова, Абакина).
    # Фамилию в данных тоже приводим к lower() для сравнения.
    found = [a for a in applicants if a.surname.lower().startswith(query)]
    found.sort(key=lambda a: a.rate_s, reverse=True)

    print(f"\nНайдено: {len(found)}")
    for a in found:
        print(f"{a.surname} {a.name}  {a.rate_s}  {a.gender}")


if __name__ == "__main__":
    main()