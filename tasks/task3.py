#!/usr/bin/env python3
# -*- coding: utf-8 -*-

if __name__ == '__main__':
    total = 0

    for num in range(21, 100):
        if num % 3 == 0:
            total += num

    print(f"Сумма чисел >20 и <100, кратных 3: {total}")
