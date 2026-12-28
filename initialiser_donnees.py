
from bd import obtenir_connexion
from donnees_test import (
    quartiers,
    stations,
    lignes,
    dessert,
    vehicules,
    conducteur,
    qualification,
    service,
    incident,
    maintenance
)


def initialiser_donnees():

    connexion = obtenir_connexion()

    try:
        curseur = connexion.cursor()

        # Verifier si la base contient deja des donnees
        curseur.execute("SELECT COUNT(*) FROM quartier")

        if curseur.fetchone()[0] > 0:
            print("La base contient deja des donnees.")
            return

        # 1. Quartiers
        curseur.executemany("""
            INSERT INTO quartier (id_quartier, nom_quartier)
            VALUES (?, ?)
        """, [
            (q["id_quartier"], q["nom_quartier"])
            for q in quartiers
        ])

        # 2. Lignes
        curseur.executemany("""
            INSERT INTO ligne (num_ligne, nom_ligne, type_ligne)
            VALUES (?, ?, ?)
        """, [
            (l["num_ligne"], l["nom_ligne"], l["type_ligne"])
            for l in lignes
        ])

        # 3. Stations
        curseur.executemany("""
            INSERT INTO station
            (code_station, nom_station, latitude, longitude, pmr, id_quartier)
            VALUES (?, ?, ?, ?, ?, ?)
        """, [
            (
                s["code_station"],
                s["nom_station"],
                s["latitude"],
                s["longitude"],
                s["pmr"],
                s["id_quartier"]
            )
            for s in stations
        ])

        # 4. Dessert
        curseur.executemany("""
            INSERT INTO dessert (num_ligne, code_station, ordre_passage)
            VALUES (?, ?, ?)
        """, [
            (d["num_ligne"], d["code_station"], d["ordre_passage"])
            for d in dessert
        ])

        # 5. Vehicules
        curseur.executemany("""
            INSERT INTO vehicule
            (immatriculation, type_vehicule, capacite, date_mise_service, etat)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (
                v["immatriculation"],
                v["type_vehicule"],
                v["capacite"],
                v["date_mise_service"],
                v["etat"]
            )
            for v in vehicules
        ])

        # 6. Conducteurs
        curseur.executemany("""
            INSERT INTO conducteur
            (id_conducteur, nom, prenom, telephone, date_embauche)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (
                c["id_conducteur"],
                c["nom"],
                c["prenom"],
                c["telephone"],
                c["date_embauche"]
            )
            for c in conducteur
        ])

        # 7. Qualifications
        curseur.executemany("""
            INSERT INTO qualification (id_conducteur, type_qualification)
            VALUES (?, ?)
        """, [
            (q["id_conducteur"], q["type_qualification"])
            for q in qualification
        ])

        # 8. Services
        curseur.executemany("""
            INSERT INTO service
            (id_service, date_service, heure_service, nb_passagers,
             nb_passagers_reduction, retard_min, num_ligne,
             immatriculation, id_conducteur)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            (
                s["id_service"],
                s["date_service"],
                s["heure_service"],
                s["nb_passagers"],
                s["nb_passagers_reduction"],
                s["retard_min"],
                s["num_ligne"],
                s["immatriculation"],
                s["id_conducteur"]
            )
            for s in service
        ])

        # 9. Incidents
        curseur.executemany("""
            INSERT INTO incident
            (id_incident, type_incident, description, statut, id_service)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (
                i["id_incident"],
                i["type_incident"],
                i["description"],
                i["statut"],
                i["id_service"]
            )
            for i in incident
        ])

        # 10. Maintenances
        curseur.executemany("""
            INSERT INTO maintenance
            (id_maintenance, date_maintenance, type_maintenance,
             cout, prestataire, immatriculation)
            VALUES (?, ?, ?, ?, ?, ?)
        """, [
            (
                m["id_maintenance"],
                m["date_maintenance"],
                m["type_maintenance"],
                m["cout"],
                m["prestataire"],
                m["immatriculation"]
            )
            for m in maintenance
        ])

        connexion.commit()
        print("Toutes les donnees ont ete inserees avec succes.")

    except Exception as erreur:
        connexion.rollback()
        print("Erreur lors de l'insertion :", erreur)

    finally:
        connexion.close()


if __name__ == "__main__":
    initialiser_donnees()
