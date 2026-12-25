#1 Бинарный поиск корня монотонной функции
def find_root(func, x_left, x_right, epsilon=1e-6):
    #Находит корень монотонной функции методом бинарного поиска. Автоматически определяет, возрастающая функция или убывающая.
    f_left = func(x_left)
    f_right = func(x_right)

    # Проверка, что корень вообще есть на отрезке
    if f_left * f_right > 0:
        raise ValueError("На концах отрезка функция одного знака — корня нет")

    # Определяем монотонность: возрастающая или убывающая
    increasing = f_right > f_left  # если f(right) > f(left) — возрастает

    while (x_right - x_left) > epsilon:
        x_mid = (x_left + x_right) / 2
        f_mid = func(x_mid)

        if f_mid == 0:
            return x_mid

        if increasing:
            # возрастающая: если f(mid) < 0 → корень правее
            if f_mid < 0:
                x_left = x_mid
            else:
                x_right = x_mid
        else:
            # убывающая: если f(mid) > 0 → корень правее
            if f_mid > 0:
                x_left = x_mid
            else:
                x_right = x_mid

    return (x_left + x_right) / 2


# Проверка на возрастающей функции
f = lambda x: x**3 - x - 2
root = find_root(f, -10.0, 10.0, epsilon=1e-6)
print(f"Корень x³ - x - 2 = 0: {root:.6f}")   

# Проверка на убывающей функции
g = lambda x: -x**3 + x + 2
root2 = find_root(g, -10.0, 10.0, epsilon=1e-6)
print(f"Корень -x³ + x + 2 = 0: {root2:.6f}")  


#Монте-Карло с while
'''
from random import random as rnd
from math import hypot, pi
# Вычисляет π методом Монте-Карло, пока оценка не станет отличаться от предыдущей меньше чем на epsilon.
def monte_carlo_pi(epsilon):

    cnt = 0
    n = 0
    prev = 0.0
    while True:
        x, y = rnd(), rnd()
        if hypot(x, y) <= 1.0:
            cnt += 1
        n += 1

        current = 4 * cnt / n
        if n > 1 and abs(current - prev) < epsilon:
            return current, n
        prev = current


for eps in (1e-1, 1e-2, 1e-3, 1e-4):
    pi_est, steps = monte_carlo_pi(eps)
    print(f"ε={eps:<6} → π≈{pi_est:.6f}  (шагов: {steps:,})  ошибка: {abs(pi_est - pi):.6f}")
'''



