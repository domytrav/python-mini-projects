import json

try:
    with open("spese.json", "r") as file:
        spese = json.load(file)
except:
    spese = []

def salva_spese(spese):
    with open("spese.json", "w") as file:
        json.dump(spese, file)

def aggiunta_spesa(spese):
    nome = input("Inserisci spesa: ").lower()
    importo = float(input("Inserisci importo: "))
    spesa = {
        "nome": nome,
        "importo": importo
    }

    spese.append(spesa)
    
    print(f"la spesa {nome} con importo {importo} è stata aggiunta")
    salva_spese(spese)

def visualizzazione_spesa(spese):
    if len(spese) == 0:
        print("Non c'è nessuna spesa")
    
    else:
        for i in spese:
            print(f"{i['nome']} - {i['importo']}€")

def totale_spese(spese):
    totale = 0
    for i in spese:
        totale = totale + i["importo"]
        
    print(f"Il totale è {totale}€")

while True:
    scelta = input("Benvenuto nel gestore spese, cosa vuoi fare? ")

    if scelta == "aggiungi spesa" or scelta == "aggiungi":
        aggiunta_spesa(spese)

    elif scelta == "visualizza spesa" or scelta == "visualizza":
        visualizzazione_spesa(spese)
    
    elif scelta == "totale spese" or scelta == "totale":
        totale_spese(spese)

    elif scelta =="esci":
        print("Sei uscito dal programma")
        break