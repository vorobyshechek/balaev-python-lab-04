values = tuple(map(int, input("Целые числа: ").split()))
if not values:
    raise SystemExit("Пустой кортеж")

length = 1
while length < len(values) and values[length] == values[0]:
    length += 1

tail = values[length:]
print("Длина серии:", length)
print("Остаток:", tail)

