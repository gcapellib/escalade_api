import requests

ENTETES = {"User-Agent": "escalade-etl/0.1 (projet d'apprentissage)"}

URL = "https://api.camptocamp.org/routes"

params = {
    "a": 14274,              # zone : France
    "act": "rock_climbing",  # activité : escalade
    "crtyp": "multi",        # type : grande voie
    "limit": 30,            # combien de voies par page ?
    "offset": 0,             # à partir de quelle voie ? (première page)
}

reponse = requests.get(URL, params=params, timeout=30, headers=ENTETES)
reponse.raise_for_status()
donnees = reponse.json()

print("Total :", donnees["total"])
print("Voies reçues sur cette page :", len(donnees["documents"]))
print(donnees["documents"][0]["locales"])
print(donnees)


