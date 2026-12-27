
import csv
import math
import shutil
import sqlite3
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent
DOSSIER = BASE / "donnees_reelles"
DB = BASE / "database" / "transport.db"


def lire_csv(nom):
    with open(DOSSIER / nom, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def distance(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def creer_secteurs(stations, nombre=8):
    points = [
        (float(s["lat"]), float(s["lon"]))
        for s in stations
    ]

    centres = [points[0]]

    while len(centres) < nombre:
        suivant = max(
            points,
            key=lambda p: min(distance(p, c) for c in centres)
        )
        centres.append(suivant)

    for _ in range(30):
        groupes = [[] for _ in centres]

        for p in points:
            index = min(
                range(len(centres)),
                key=lambda i: distance(p, centres[i])
            )
            groupes[index].append(p)

        nouveaux = []
        for i, groupe in enumerate(groupes):
            if groupe:
                nouveaux.append((
                    sum(p[0] for p in groupe) / len(groupe),
                    sum(p[1] for p in groupe) / len(groupe)
                ))
            else:
                nouveaux.append(centres[i])

        centres = nouveaux

    return centres


def importer():
    if not DB.exists():
        raise FileNotFoundError("Base SQLite introuvable.")

    routes = lire_csv("routes.csv")
    stops = lire_csv("stops.csv")
    associations = lire_csv("route_stops.csv")

    par_ligne = {}
    for route in routes:
        par_ligne.setdefault(route["line_ref"], []).append(route)

    nombre_stations = {}
    for a in associations:
        nombre_stations[a["route_id"]] = (
            nombre_stations.get(a["route_id"], 0) + 1
        )

    retenus = {}
    for numero, candidats in par_ligne.items():
        retenus[numero] = max(
            candidats,
            key=lambda r: nombre_stations.get(r["route_id"], 0)
        )

    routes_retenues = {
        r["route_id"]: r for r in retenus.values()
    }

    associations_retenues = [
        a for a in associations
        if a["route_id"] in routes_retenues
    ]

    ids_utilises = {
        a["stop_id"] for a in associations_retenues
    }

    stations_par_id = {
        s["stop_id"]: s for s in stops
    }

    stations_utilisees = [
        stations_par_id[i]
        for i in ids_utilises
        if i in stations_par_id
    ]

    centres = creer_secteurs(stations_utilisees)
    horodatage = datetime.now().strftime("%Y%m%d_%H%M%S")
    sauvegarde = DB.with_name(
        f"transport_backup_{horodatage}.db"
    )
    shutil.copy2(DB, sauvegarde)

    connexion = sqlite3.connect(DB)
    connexion.execute("PRAGMA foreign_keys = ON")

    try:
        with connexion:
            secteurs = [
                "Secteur géographique 01",
                "Secteur géographique 02",
                "Secteur géographique 03",
                "Secteur géographique 04",
                "Secteur géographique 05",
                "Secteur géographique 06",
                "Secteur géographique 07",
                "Secteur géographique 08"
            ]

            for nom in secteurs:
                connexion.execute(
                    "INSERT OR IGNORE INTO quartier (nom_quartier) VALUES (?)",
                    (nom,)
                )

            ids_quartiers = {
                nom: connexion.execute(
                    "SELECT id_quartier FROM quartier WHERE nom_quartier = ?",
                    (nom,)
                ).fetchone()[0]
                for nom in secteurs
            }

            connexion.execute("DELETE FROM dessert")
            connexion.execute("DELETE FROM station")

            for numero, route in retenus.items():
                mode = (
                    "tramway"
                    if route["mode"].lower() == "tram"
                    else route["mode"].lower()
                )

                connexion.execute("""
                    INSERT INTO ligne (num_ligne, nom_ligne, type_ligne)
                    VALUES (?, ?, ?)
                    ON CONFLICT(num_ligne) DO UPDATE SET
                        nom_ligne = excluded.nom_ligne,
                        type_ligne = excluded.type_ligne
                """, (
                    numero,
                    f"Ligne {numero}",
                    mode
                ))

            for station in stations_utilisees:
                point = (
                    float(station["lat"]),
                    float(station["lon"])
                )

                secteur_index = min(
                    range(len(centres)),
                    key=lambda i: distance(point, centres[i])
                )

                quartier_id = ids_quartiers[secteurs[secteur_index]]

                # Valeur PMR simulée, non issue d'une source officielle.
                pmr = int(int(station["stop_id"]) % 2 == 0)

                connexion.execute("""
                    INSERT INTO station (
                        code_station, nom_station, latitude,
                        longitude, pmr, id_quartier
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    station["stop_id"],
                    station["stop_name"],
                    float(station["lat"]),
                    float(station["lon"]),
                    pmr,
                    quartier_id
                ))

            sequences = {}
            for a in associations_retenues:
                sequences.setdefault(a["route_id"], []).append(a)

            total_associations = 0

            for route_id, route in routes_retenues.items():
                sequence = sorted(
                    sequences.get(route_id, []),
                    key=lambda a: int(a["stop_sequence"])
                )

                deja_vues = set()
                ordre = 1

                for a in sequence:
                    code = a["stop_id"]

                    if code not in ids_utilises or code in deja_vues:
                        continue

                    deja_vues.add(code)

                    connexion.execute("""
                        INSERT INTO dessert (
                            num_ligne, code_station, ordre_passage
                        )
                        VALUES (?, ?, ?)
                    """, (
                        route["line_ref"],
                        code,
                        ordre
                    ))

                    ordre += 1
                    total_associations += 1

            verification = connexion.execute(
                "PRAGMA foreign_key_check"
            ).fetchall()

            if verification:
                raise RuntimeError(
                    f"Problème de clés étrangères : {verification}"
                )

        print("\nIMPORTATION TERMINÉE")
        print("Sauvegarde :", sauvegarde.name)
        print("Lignes :", len(retenus))
        print("Stations :", len(stations_utilisees))
        print("Associations :", total_associations)

        for table in ("quartier", "station", "ligne", "dessert"):
            total = connexion.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table} : {total}")

    except Exception:
        connexion.rollback()
        raise

    finally:
        connexion.close()


if __name__ == "__main__":
    importer()
