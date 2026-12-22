def proverka_luna(nomer):
    summa = 0
    vtoraya = False  # каждую вторую цифру справа нужно удвоить

    # идём по цифрам с конца номера к началу
    for i in range(len(nomer) - 1, -1, -1):
        tsifra = int(nomer[i])
        if vtoraya:
            tsifra = tsifra * 2
            if tsifra > 9:
                tsifra = tsifra - 9
        summa = summa + tsifra
        vtoraya = not vtoraya

    return summa % 10 == 0

while True:
    nomer = input("\nВведите номер карты (пустая строка — выход): ")
    if nomer == "":
        print("До свидания!")
        break
    nomer = nomer.replace(" ", "").replace("-", "")

tolko_tsifry = True
    for simvol in nomer:
        if simvol not in "0123456789":
            tolko_tsifry = False

if not tolko_tsifry:
        print("Номер должен содержать только цифры (пробелы и дефисы допустимы).")
    elif len(nomer) < 13 or len(nomer) > 19:
        print("Длина номера должна быть от 13 до 19 цифр.")
    elif proverka_luna(nomer):
        print("Номер корректен.")
    else:
        print("Номер не прошёл проверку по алгоритму Луна.")
