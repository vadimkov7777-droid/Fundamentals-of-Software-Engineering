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