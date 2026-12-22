while True:
    pakety = input("Введите последовательность из 0 и 1 (минимум 5 символов): ")

    oshibka = False
    for simvol in pakety:
        if simvol != '0' and simvol != '1':
            oshibka = True

    if len(pakety) < 5:
        print("Длина строки должна быть не меньше 5!")
    elif oshibka:
        print("Неверный ввод. Используйте только символы '0' и '1'!")
    else:
        break

vsego = len(pakety)
poteryano = pakety.count('0')

seriya = 0
samaya_dlinnaya = 0
for paket in pakety:
    if paket == '0':
        seriya = seriya + 1
        if seriya > samaya_dlinnaya:
            samaya_dlinnaya = seriya
    else:
        seriya = 0

protsent_poter = poteryano / vsego * 100

if protsent_poter <= 1:
    kachestvo = "отличное"
elif protsent_poter <= 5:
    kachestvo = "хорошее"
elif protsent_poter <= 10:
    kachestvo = "удовлетворительное"
elif protsent_poter <= 20:
    kachestvo = "плохое"
else:
    kachestvo = "критическое состояние сети"

print(f"Общее количество пакетов: {vsego}")
print(f"Количество потерянных пакетов: {poteryano}")
print(f"Длина самой длинной последовательности потерянных пакетов: {samaya_dlinnaya}")
print(f"Процент потерь: {protsent_poter:.1f}%")
print(f"Качество связи: {kachestvo}")




