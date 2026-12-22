n = int(input("Введите количество строк n: "))
m = int(input("Введите количество столбцов m: "))

print(f"\nПРЯМОУГОЛЬНИК {n}x{m}:")
for i in range(n):
    for j in range(m):
        print('#', end='')
    print()