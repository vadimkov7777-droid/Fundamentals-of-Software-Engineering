def razdelit_predlozheniya(stroka):
    predlozheniya = []
    nachalo = 0

    for i in range(len(stroka)):
        if stroka[i] == "." or stroka[i] == "!" or stroka[i] == "?":
            predlozhenie = stroka[nachalo:i + 1].strip()

            if predlozhenie != "":
                predlozheniya.append(predlozhenie)

            nachalo = i + 1

    return predlozheniya
