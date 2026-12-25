'''
Задание:
Пусть будет класс Person lastName, firstName

Пусть будет класс наследник от него - Абитуриент
дополнительно - rateRus, rateMat, rateInf
сделать два свойства:
full_name - выдаёт фамилию и имя через пробел
total_score - выдаёт сумму баллов по трем экзаменам

конструктур должен принять такие данные: Abit("Иванов", "Пётр", 82, 70, 75)
создать список из абитуриентов и отсортировать по убыванию рейтинга
если одинаковый, то по возрастанию full_name
'''
class Person:
    def __init__(self, last_name, first_name):
        self.last_name = last_name
        self.first_name = first_name


class Abit(Person):
    def __init__(self, last_name, first_name, rate_rus, rate_mat, rate_inf):
        super().__init__(last_name, first_name)
        self.rate_rus = rate_rus
        self.rate_mat = rate_mat
        self.rate_inf = rate_inf

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}"

    @property
    def total_score(self):
        return self.rate_rus + self.rate_mat + self.rate_inf


abits = [
    Abit("Иванов", "Пётр", 82, 70, 75),
    Abit("Сидоров", "Иван", 90, 85, 88),
    Abit("Петров", "Алексей", 82, 70, 75),
    Abit("Абрамов", "Олег", 95, 92, 91),
]

abits_sorted = sorted(abits, key=lambda a: (-a.total_score, a.full_name))

for a in abits_sorted:
    print(f"{a.full_name} — {a.total_score}")