# creo il tabellone 3x3
tabellone = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

# controllo se qualcuno ha vinto
def controllo(tabellone):
    # controllo righe, colonne e diagonali
    if tabellone[0][0] == tabellone[0][1] == tabellone[0][2] != " " or \
       tabellone[1][0] == tabellone[1][1] == tabellone[1][2] != " " or \
       tabellone[2][0] == tabellone[2][1] == tabellone[2][2] != " " or \
       tabellone[0][0] == tabellone[1][0] == tabellone[2][0] != " " or \
       tabellone[0][1] == tabellone[1][1] == tabellone[2][1] != " " or \
       tabellone[0][2] == tabellone[1][2] == tabellone[2][2] != " " or \
       tabellone[0][0] == tabellone[1][1] == tabellone[2][2] != " " or \
       tabellone[0][2] == tabellone[1][1] == tabellone[2][0] != " ":
        return True
    return False

# turno iniziale
turno = "X"

while True:
    # scelgo posizione
    riga = int(input("riga (0-2): "))
    colonna = int(input("colonna (0-2): "))

    # inserisco simbolo
    if tabellone[riga][colonna] == " ":
        tabellone[riga][colonna] = turno

        # cambio turno
        turno = "O" if turno == "X" else "X"
    else:
        print("casella già usata")

    # stampo tabellone
    for i, r in enumerate(tabellone):
        print(r[0], "|", r[1], "|", r[2])
        if i < 2:
            print("---------")

    # controllo vittoria
    if controllo(tabellone):
        print("vinto")
        break