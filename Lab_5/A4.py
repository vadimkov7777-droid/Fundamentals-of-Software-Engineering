def raskodirovat(stroka):
    rezultat = ""
    i = 0

    while i < len(stroka):
        if stroka[i].isdigit():
            kolichestvo = int(stroka[i])
            i = i + 1

            if i < len(stroka):
                rezultat = rezultat + stroka[i] * kolichestvo
        else:
            rezultat = rezultat + stroka[i]

        i = i + 1

    return rezultat

def prochitat_belki():
    belki = []

    file = open("sequences.txt", "r", encoding="utf-8")

    for stroka in file:
        dannye = stroka.strip().split("\t")

        if len(dannye) >= 3:
            nazvanie = dannye[0]
            organizm = dannye[1]
            cepochka = raskodirovat("".join(dannye[2:]))

            # В список добавляем название, организм и цепочку
            belki.append([nazvanie, organizm, cepochka])

    file.close()
    return belki

def nayti_belok(belki, nazvanie):
    for belok in belki:
        if belok[0].lower() == nazvanie.lower():
            return belok

    return None

def poisk(belki, posledovatelnost):
    posledovatelnost = raskodirovat(posledovatelnost)
    naydeno = []

    for belok in belki:
        if posledovatelnost in belok[2]:
            naydeno.append(belok)

    return naydeno

def sravnit_belki(belok1, belok2):
    cepochka1 = belok1[2]
    cepochka2 = belok2[2]

    razlichiya = 0
    dlina = min(len(cepochka1), len(cepochka2))

    for i in range(dlina):
        if cepochka1[i] != cepochka2[i]:
            razlichiya = razlichiya + 1

    # Если длины разные, учитываем оставшиеся символы
    razlichiya = razlichiya + abs(len(cepochka1) - len(cepochka2))

    return razlichiya

def nayti_chastuyu(belok):
    cepochka = belok[2]
    bukvy = "ACDEFGHIKLMNPQRSTVWY"

    chastaya_bukva = ""
    maksimum = 0

    for bukva in bukvy:
        kolichestvo = cepochka.count(bukva)

        if kolichestvo > maksimum:
            maksimum = kolichestvo
            chastaya_bukva = bukva

    return chastaya_bukva, maksimum