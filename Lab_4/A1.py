import random
import time

while True:
    try:
        kolichestvo = int(input("Введите количество примеров: "))
        if kolichestvo > 0:
            break
        print("Количество примеров должно быть больше нуля!")
    except ValueError:
        print("Пожалуйста, введите целое число!")

pravilnye = 0
obshchee_vremya = 0

for nomer in range(1, kolichestvo + 1):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    print(f"Вопрос {nomer}/{kolichestvo}")

vremya_nachala = time.time()
while True:
    try:
        otvet = int(input(f"{a} × {b} = "))
        break
    except ValueError:
        print("Пожалуйста, введите целое число!")
vremya_otveta = time.time() - vremya_nachala
obshchee_vremya = obshchee_vremya + vremya_otveta

if otvet == a * b:
    print(f"Верно! (Время: {vremya_otveta:.1f} сек)")
    pravilnye = pravilnye + 1
else:
    print(f"Неверно! Правильно: {a * b} (Время: {vremya_otveta:.1f} сек)")

srednee_vremya = obshchee_vremya / kolichestvo
protsent = pravilnye / kolichestvo * 100
print("=" * 50)
print("СТАТИСТИКА:")
print("=" * 50)
print(f"Общее время: {obshchee_vremya:.1f} секунд")
print(f"Среднее время на вопрос: {srednee_vremya:.1f} сек")
print(f"Правильных ответов: {pravilnye}/{kolichestvo}")
print(f"Процент правильных: {protsent:.1f}%")