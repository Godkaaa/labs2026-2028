"""
Задача 5: «Сбалансированные абитуриенты»
Метод представления данных: class.

Каждая запись — объект класса Applicant с полями и полезными методами.
Сбалансированный — разница между max и min из трёх оценок <= 10.
"""
import csv

FILENAME = "applicants.csv"


class Applicant:
    def __init__(self, surname, name, gender, rate_r, rate_m, rate_i):
        self.surname = surname
        self.name = name
        self.gender = gender
        self.rate_r = rate_r
        self.rate_m = rate_m
        self.rate_i = rate_i
        # rate_s не передаём извне — вычисляем из трёх оценок,
        # чтобы объект нельзя было создать с несогласованной суммой.
        self.rate_s = rate_r + rate_m + rate_i

    @property
    def balance_spread(self):
        """Разница между максимальной и минимальной оценкой."""
        rates = (self.rate_r, self.rate_m, self.rate_i)
        return max(rates) - min(rates)

    @property
    def is_balanced(self):
        return self.balance_spread <= 10

    def __repr__(self):
        # Удобно для отладки: print(applicant) покажет читаемую строку.
        return (f"Applicant({self.surname} {self.name}, "
                f"sum={self.rate_s}, rates=({self.rate_r},"
                f"{self.rate_m},{self.rate_i}))")


def load_applicants(filename=FILENAME):
    result = []
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            # rate_s из CSV игнорируем — конструктор посчитает его сам.
            result.append(Applicant(
                row["surname"], row["name"], row["gender"],
                int(row["rate_r"]), int(row["rate_m"]), int(row["rate_i"]),
            ))
    return result


def main():
    applicants = load_applicants()
    # Фильтр по вычисляемому свойству — читается почти как условие задачи.
    balanced = [a for a in applicants if a.is_balanced]
    balanced.sort(key=lambda a: a.rate_s, reverse=True)

    print(f"Сбалансированные - всего: {len(balanced)}")
    for a in balanced:
        print(f"{a.surname} {a.name}  {a.rate_s}  "
              f"({a.rate_r}, {a.rate_m}, {a.rate_i})")


if __name__ == "__main__":
    main()