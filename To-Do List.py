attività = []

def salva():
    with open("attività.txt" "w", encoding="utf-8") as file:
        for elemento in attività:
            file.write(elemento + "\n")

try:
    with open("attività.txt", "r", encoding="utf-8") as file:
        attività = [riga.strip() for riga in file]
except FileNotFoundError:
    attività = []

while True:
    scelta = input("aggiungere / rimuovere / visualizzare / uscire: ")

    if scelta == "aggiungere":
        aggiunta = input("cosa vuoi aggiungere: ")
        attività.append(aggiunta)
        salva()
        
    elif scelta == "rimuovere":
        numero = 1
        for elemento in attività:
            print(numero, elemento)
            numero += 1

        indice = int(input("quale elemento vuoi rimuovere: ")) - 1
        attività.pop(indice)
        salva()

    elif scelta == "visualizzare":
        numero = 1
        for elemento in attività:
            print(numero, elemento)
            numero += 1

    elif scelta == "uscire":
        print("esco")
        break

