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