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