values = list(map(int, input("Десять чисел: ").split()))
if len(values) != 10:
    raise SystemExit("Требуется десять чисел")

product = 1
count = 0
for value in values:
    if value > 0:
        product *= value
        count += 1

print("Произведение:", product)
print("Количество:", count)

