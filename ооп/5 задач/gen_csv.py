"""
Генератор файла applicants.csv со случайными абитуриентами.
Использование:  python gen_csv.py [count]
По умолчанию count = 500.
"""
import csv
import random
import sys

# --- Словари фамилий, имён ---
# Разделены по полу, чтобы фамилия и имя согласовывались
# (Иванов + Сергей, а не Иванов + Юлия).
SURNAMES_M = ["Иванов", "Петров", "Сидоров", "Андреев", "Макаров", "Зайцев",
              "Смирнов", "Абакумов", "Степанов", "Михайлов", "Новиков",
              "Семёнов", "Потапов", "Кузнецов", "Волков", "Морозов"]
SURNAMES_F = ["Иванова", "Петрова", "Сидорова", "Андреева", "Макарова",
              "Зайцева", "Смирнова", "Абакумова", "Степанова", "Михайлова",
              "Новикова", "Семёнова", "Потапова", "Кузнецова", "Волкова",
              "Морозова"]
NAMES_M = ["Сергей", "Матвей", "Кирилл", "Дмитрий", "Артём", "Иван",
           "Евгений", "Алексей", "Павел", "Никита"]
NAMES_F = ["Юлия", "Ирина", "Полина", "Екатерина", "Светлана", "Ольга",
           "Анна", "Мария", "Дарья", "Елена"]

# Веса для оценок: чуть больше средних значений, чтобы распределение было реалистичным
def gen_rate():
    return random.randint(55, 100)

def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 500

    with open("applicants.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        # Заголовок: id, фамилия, имя, пол, rate_r, rate_m, rate_i, rate_s
        writer.writerow(["id", "surname", "name", "gender",
                         "rate_r", "rate_m", "rate_i", "rate_s"])

        for i in range(1, count + 1):
            # Пол выбирается равновероятно; от него зависят фамилия и имя
            gender = random.choice(["male", "female"])
            if gender == "male":
                surname = random.choice(SURNAMES_M)
                name = random.choice(NAMES_M)
            else:
                surname = random.choice(SURNAMES_F)
                name = random.choice(NAMES_F)

            r = gen_rate()   # русский
            m = gen_rate()   # математика
            inf = gen_rate() # информатика
            s = r + m + inf  # суммарный балл - храним, чтобы не пересчитывать

            writer.writerow([i, surname, name, gender, r, m, inf, s])

    print(f"Сгенерировано {count} записей → applicants.csv")

if __name__ == "__main__":
    main()