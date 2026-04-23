import requests

base_url = "https://api.open-meteo.com/v1/forecast"

latitudine = float(input("Inserisci latitudine: "))
longitudine = float( input("Inserisci longitudine: "))

params = {
    "latitude": latitudine,
    "longitude": longitudine,
    "current_weather": True
}

risposta = requests.get(base_url, params=params)

dati_meteo = risposta.json()

print(f"La temperatura è di {dati_meteo["current_weather"]["temperature"]} gradi")