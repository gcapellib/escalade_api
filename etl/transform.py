import json
import math
from pathlib import Path

RAYON_TERRE = 6378137   

def lat_lon(doc):
    """Renvoie (latitude, longitude) en degrés d'une voie."""
    x, y = coordonnees_3857(doc)
    lon = math.degrees(x / RAYON_TERRE)
    lat = math.degrees(2 * math.atan(math.exp(y / RAYON_TERRE)) - math.pi / 2)
    return (lat, lon)


def transformer_voie(doc):
    """Un document brut Camptocamp → un dict pour la table voie."""
    lat, lon = lat_lon(doc)
    return {
        "id_c2c": doc["document_id"],
        "nom": titre_fr(doc),
        "secteur": secteur_fr(doc),
        "departement": departement_fr(doc),
        "cotation_globale": doc["global_rating"],
        "hauteur_m": doc["height_diff_difficulties"],
        "cotation_max": doc["rock_free_rating"],
        "cotation_obligatoire": doc["rock_required_rating"],
        "equipement": doc["equipment_rating"],
        "latitude": lat,
        "longitude": lon,
        "url": f"https://www.camptocamp.org/routes/{doc['document_id']}",

    }

def titre_fr(doc):
    """Renvoie le titre français d'une voie, ou None s'il n'y en a pas."""
    for loc in doc["locales"]:
        if loc["lang"] == "fr":
            return loc["title"]
    return None

def secteur_fr(doc):
    """Renvoie le nom du secteur français d'une voie, ou None s'il n'y en a pas."""
    for loc in doc["locales"]:
        if loc["lang"] == "fr":
            return loc["title_prefix"]
    return None

def departement_fr(doc):
    """Renvoie le département (en français) d'une voie, ou None."""
    for area in doc["areas"]:
        if area["area_type"] == "admin_limits":
            for loc in area["locales"]:
                if loc["lang"] == "fr":
                    return loc["title"]
    return None

def coordonnees_3857(doc):
    """Renvoie [x, y] en mètres (Web Mercator) d'une voie."""
    texte = doc["geometry"]["geom"]          
    geom = json.loads(texte)         
    return geom["coordinates"]              

def transformer_orientation(doc):
    """Une voie, une liste de lignes pour voie_orientation."""
    lignes = []
    for o in doc["orientations"]:
        lignes.append({"id_c2c": doc["document_id"], "orientation": o})
    return lignes

def transformer_massif(doc):
    """Une voie → une liste de lignes pour voie_massif."""
    lignes = []
    for area in doc["areas"]:
        if area["area_type"] == "range":
            for loc in area["locales"]:
                if loc["lang"] == "fr":
                    lignes.append({"id_c2c": doc["document_id"], "massif": loc["title"]})
    return lignes


    