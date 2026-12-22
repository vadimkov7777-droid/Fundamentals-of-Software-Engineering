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


def vypolnit_komandy(belki, imya):
    komandy_file = open("commands.txt", "r", encoding="utf-8")
    rezultat_file = open("genedata.txt", "w", encoding="utf-8")

    rezultat_file.write(imya + "\n")
    rezultat_file.write("Генетический поиск\n")

    nomer = 0

    for stroka in komandy_file:
        dannye = stroka.strip().split("\t")

        if len(dannye) == 0 or dannye[0] == "":
            continue

        nomer = nomer + 1
        komanda = dannye[0].lower()

        rezultat_file.write("-" * 60 + "\n")
        rezultat_file.write(str(nomer).zfill(3) + "  " + stroka)

        if komanda == "search":
            posledovatelnost = dannye[1]
            naydeno = poisk(belki, posledovatelnost)

            if len(naydeno) == 0:
                rezultat_file.write("NOT FOUND\n")
            else:
                rezultat_file.write("organism                       protein\n")

                for belok in naydeno:
                    rezultat_file.write(belok[1] + "    " + belok[0] + "\n")

        elif komanda == "diff":
            nazvanie1 = dannye[1]
            nazvanie2 = dannye[2]

            belok1 = nayti_belok(belki, nazvanie1)
            belok2 = nayti_belok(belki, nazvanie2)

            rezultat_file.write("amino-acids difference:\n")

            if belok1 == None or belok2 == None:
                if belok1 == None:
                    rezultat_file.write("MISSING: " + nazvanie1 + "\n")
                if belok2 == None:
                    rezultat_file.write("MISSING: " + nazvanie2 + "\n")
            else:
                razlichiya = sravnit_belki(belok1, belok2)
                rezultat_file.write(str(razlichiya) + "\n")

        elif komanda == "mode":
            nazvanie = dannye[1]
            belok = nayti_belok(belki, nazvanie)

            rezultat_file.write("amino-acid occurs:\n")

            if belok == None:
                rezultat_file.write("MISSING: " + nazvanie + "\n")
            else:
                bukva, kolichestvo = nayti_chastuyu(belok)
                rezultat_file.write(bukva + "    " + str(kolichestvo) + "\n")

    komandy_file.close()
    rezultat_file.close()