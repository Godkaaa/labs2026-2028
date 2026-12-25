"""
Задача 4: «Лучшие по предметам»
Метод представления данных: dict.

Каждая запись абитуриента — словарь с ключами:
surname, name, gender, rate_r, rate_m, rate_i, rate_s.
"""
import csv

FILENAME = "applicants.csv"


def load_dicts(filename=FILENAME):
    result = []
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            # Числовые поля приводим к int сразу при загрузке,
            # чтобы дальше не делать int() в каждом сравнении.
            result.append({
                "surname": row["surname"],
                "name": row["name"],
                "gender": row["gender"],
                "rate_r": int(row["rate_r"]),
                "rate_m": int(row["rate_m"]),
                "rate_i": int(row["rate_i"]),
                "rate_s": int(row["rate_s"]),
            })
    return result


def top3(applicants, key):
    """Возвращает топ-3 по полю key с сортировкой по убыванию балла."""
    # Стабильная сортировка по убыванию; при равенстве — по фамилии
    ranked = sorted(applicants, key=lambda a: (-a[key], a["surname"], a["name"]))
    return ranked[:3]


def main():
    applicants = load_dicts()
    # Пары (ключ в dict, человекочитаемое название) — чтобы один цикл
    # обслуживал все три предмета.
    subjects = [
        ("rate_r", "Русский язык"),
        ("rate_m", "Математика"),
        ("rate_i", "Информатика"),
    ]

    for key, title in subjects:
        print(f"\n=== {title} ({key}) ===")
        for i, a in enumerate(top3(applicants, key), start=1):
            print(f"{i}. {a['surname']} {a['name']} — {a[key]}")


if __name__ == "__main__":
    main()