#!/usr/bin/env python3
# -*- coding: utf-8 -*-

if __name__ == '__main__':
    m = int(input("Введите номер месяца (1-12): "))

    if m in [1, 3, 5, 7, 8, 10, 12]:
        print(f"В месяце {m} — 31 день")
    elif m in [4, 6, 9, 11]:
        print(f"В месяце {m} — 30 дней")
    elif m == 2:
        print(f"В месяце {m} — 28 дней")
    else:
        print("Ошибка: неверный номер месяца")
