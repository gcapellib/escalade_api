import os
import json
from pathlib import Path
from transform import transformer_voie, transformer_orientation, transformer_massif
from dotenv import load_dotenv
import psycopg

load_dotenv()

conn = psycopg.connect(
    host="localhost",
    port=os.environ["POSTGRES_PORT"],
    dbname=os.environ["POSTGRES_DB"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
)

page = json.load(open(Path("data/raw/page_001.json"), encoding="utf-8"))

with conn.cursor() as cur:

    for doc in page["documents"]:
        voie = transformer_voie(doc)

        cur.execute(
            """
            insert into voie (id_c2c, nom, secteur, departement, cotation_globale,
                            cotation_max, cotation_obligatoire, equipement,
                            hauteur_m, latitude, longitude, url)
            values (%(id_c2c)s, %(nom)s, %(secteur)s, %(departement)s, %(cotation_globale)s,
                    %(cotation_max)s, %(cotation_obligatoire)s, %(equipement)s,
                    %(hauteur_m)s, %(latitude)s, %(longitude)s, %(url)s)
            on conflict (id_c2c) do update set
                nom = excluded.nom,
                secteur = excluded.secteur,
                departement = excluded.departement,
                cotation_globale = excluded.cotation_globale,
                cotation_max = excluded.cotation_max,
                cotation_obligatoire = excluded.cotation_obligatoire,
                equipement = excluded.equipement,
                hauteur_m = excluded.hauteur_m,
                latitude = excluded.latitude,
                longitude = excluded.longitude,
                url = excluded.url
            returning id
            """,
            voie,
        )
        voie_id = cur.fetchone()[0]
        print("id donné par PostgreSQL :", voie_id)

        for ligne in transformer_orientation(doc):
            cur.execute(
            """
            insert into voie_orientation (voie_id, orientation)
            values (%(voie_id)s, %(orientation)s)
            on conflict (voie_id, orientation) do nothing
            """,
            {"voie_id": voie_id, "orientation": ligne["orientation"]},
        )

        for ligne in transformer_massif(doc):
            cur.execute(
            """
            insert into voie_massif (voie_id, massif)
            values (%(voie_id)s, %(massif)s)
            on conflict (voie_id, massif) do nothing
            """,
            {"voie_id": voie_id, "massif": ligne["massif"]},
        )

conn.commit()
conn.close()