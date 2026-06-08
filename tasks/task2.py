#!/usr/bin/env python3
# -*- coding: utf-8 -*-

if __name__ == '__main__':
    x = float(input("Введите x: "))
    y = float(input("Введите y: "))

    # Находим максимум из x²y и xy²
    val1 = x ** 2 * y
    val2 = x * y ** 2
    if val1 > val2:
        max_val = val1
    else:
        max_val = val2

    # Находим минимум из (x-y) и (x+2y)
    diff = x - y
    sum2 = x + 2 * y
    if diff < sum2:
        min_val = diff
    else:
        min_val = sum2

    # Вычисляем результат
    U = max_val ** 2 + min_val ** 2
    print(f"U = {U}")
