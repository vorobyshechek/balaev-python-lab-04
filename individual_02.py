import math

values = list(map(float, input("Числа: ").split()))
if not values or not all(map(math.isfinite, values)):
    raise SystemExit("Нужен непустой список конечных чисел")

total = sum(v for v in values if v > 0)
mods = [abs(v) for v in values]
i = mods.index(max(mods))
j = mods.index(min(mods))
left, right = sorted((i, j))
product = 1
for value in values[left + 1:right]:
    product *= value

ordered = sorted(values, reverse=True)
print("Сумма:", total)
print("Произведение:", product)
print("Исходный список:", values)
print("По убыванию:", ordered)

