def sozdat_abbreviaturu(stroka):
    slova = stroka.split()
    abbreviatura = ""

    for slovo in slova:
        if len(slovo) >= 3:
            abbreviatura = abbreviatura + slovo[0].upper()

    return abbreviatura