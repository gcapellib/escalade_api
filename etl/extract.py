import requests
import json
from pathlib import Path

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

DOSSIER_RAW = Path("data/raw")
chemin = DOSSIER_RAW / "page_001.json"

with open(chemin, "w", encoding="utf-8") as f:
    json.dump(donnees, f, ensure_ascii=False, indent=2)

print("Total chez Camptocamp :", donnees["total"])
print("Sauvé :", chemin)


