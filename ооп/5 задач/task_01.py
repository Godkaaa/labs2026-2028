"""
Задача 1: «Статистика по полу»
Метод представления данных: tuple.

Каждая запись абитуриента хранится как кортеж:
    (surname, name, gender, rate_r, rate_m, rate_i, rate_s)
"""
import csv
from collections import defaultdict

FILENAME = "applicants.csv"


def load_tuples(filename=FILENAME):
    """Читает CSV и возвращает список кортежей."""
    records = []
    with open(filename, encoding="utf-8") as f:
        # DictReader даёт доступ по имени столбца — устойчиво к перестановке
        # столбцов в CSV, в отличие от csv.reader.
        reader = csv.DictReader(f)
        for row in reader:
            records.append((
                row["surname"],
                row["name"],
                row["gender"],
                int(row["rate_r"]),
                int(row["rate_m"]),
                int(row["rate_i"]),
                int(row["rate_s"]),
            ))
    return records


def main():
    records = load_tuples()

    # defaultdict(list) избавляет от проверки «есть ли ключ»
    # при первом добавлении в группу.
    groups = defaultdict(list)
    for rec in records:
        groups[rec[2]].append(rec)  # rec[2] — gender

    print(f"{'Пол':<8}{'Кол-во':<8}{'Ср.rate_r':<11}{'Ср.rate_m':<11}"
          f"{'Ср.rate_i':<11}{'Ср.rate_s':<11}{'Макс':<6}{'Мин':<6}")
    # Явно перечисляем оба пола, чтобы порядок вывода был стабильным
    # (defaultdict сам по себе порядок не гарантирует по смыслу задачи).
    for gender in ("male", "female"):
        grp = groups.get(gender, [])
        if not grp:
            continue
        n = len(grp)
        # Индексы: 3 — rate_r, 4 — rate_m, 5 — rate_i, 6 — rate_s
        avg_r = sum(r[3] for r in grp) / n
        avg_m = sum(r[4] for r in grp) / n
        avg_i = sum(r[5] for r in grp) / n
        avg_s = sum(r[6] for r in grp) / n
        max_s = max(r[6] for r in grp)
        min_s = min(r[6] for r in grp)

        print(f"{gender:<8}{n:<8}{avg_r:<11.1f}{avg_m:<11.1f}"
              f"{avg_i:<11.1f}{avg_s:<11.1f}{max_s:<6}{min_s:<6}")


if __name__ == "__main__":
    main()