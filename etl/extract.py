import requests
import json
import time
from pathlib import Path

ENTETES = {"User-Agent": "escalade-etl/0.1 (projet d'apprentissage)"}

URL = "https://api.camptocamp.org/routes"

page = 1
offset = 0
total = 1

while offset < total:

    params = {
        "a": 14274,                     # zone : France
        "act": "rock_climbing",         # activité : escalade
        "crtyp": "multi",               # type : grande voie
        "limit": 500,                   # combien de voies par page ?
        "offset": (page - 1) * 500,     # à partir de quelle voie ? (première page)
    }

    reponse = requests.get(URL, params=params, timeout=30, headers=ENTETES)
    reponse.raise_for_status()
    donnees = reponse.json()
    total = donnees["total"]

    DOSSIER_RAW = Path("data/raw")
    chemin = DOSSIER_RAW / f"page_{page:03d}.json"
    print(f"Page {page} : {len(donnees['documents'])} voies, sauvegarde dans {chemin}")

    page += 1
    offset += len(donnees['documents'])
    time.sleep(1)

    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)

print("Total chez Camptocamp :", donnees["total"])



