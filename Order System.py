def crea_ordine(cliente, *prodotti, **info_extra):
    print("Cliente: ", cliente)

    print("Prodotti ordinati: ")
    for prodotto in prodotti:
        print("-", prodotto)
    
    print("Informazioni extra: ")
    for chiave, valore in info_extra.items():
        print(chiave, " = ", valore)
    
cliente = input("Cliente: ")

prodotti = []
while True:
    prodotto = input("Inserisci prodotto (o 'stop'): ")
    if prodotto == "stop":
        break
    prodotti.append(prodotto)

info_extra = {}
while True:
    key = input("Nome info extra (stop per finire): ")
    if key == "stop":
        break
    value = input(f"Valore per {key}: ")
    info_extra[key] = value

crea_ordine(cliente, *prodotti, **info_extra)