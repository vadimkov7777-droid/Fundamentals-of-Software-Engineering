tekst = input("Введите текст: ")
def ubrat_skobki(stroka):
    novaya_stroka = ""
    uroven = 0

    for bukva in stroka:
        if bukva == "(":
            uroven = uroven + 1
        elif bukva == ")":
            if uroven > 0:
                uroven = uroven - 1
        elif uroven == 0:
            novaya_stroka = novaya_stroka + bukva

    return " ".join(novaya_stroka.split())

print("Результат:", ubrat_skobki(tekst))