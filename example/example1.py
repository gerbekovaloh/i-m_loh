import math

x = float(input("Введите x: "))

if x <= 0:
    y = 2 * x * x + math.cos(x)
elif x < 5:
    y = x + 1
else:
    y = math.sin(2 * x) - x * x

print(f"y = {y}")
