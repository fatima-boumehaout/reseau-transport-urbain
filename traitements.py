from datetime import date
import fonctions
from algos import (
    frequentation_par_ligne,
    retard_moyen_par_ligne,
    trier_lignes_par_frequentation,
    vehicules_maintenance_urgente,
    verifier_service,
    rechercher_station,
)


def stats_frequentation():
    services = fonctions.lister_services()
    return trier_lignes_par_frequentation(frequentation_par_ligne(services))


def stats_retards():
    return retard_moyen_par_ligne(fonctions.lister_services())


def retard_moyen_global():
    services = fonctions.lister_services()
    if len(services) == 0:
        return 0
    total = 0
    for s in services:
        total = total + s["retard_min"]
    return total / len(services)


def vehicules_urgents():
    return vehicules_maintenance_urgente(
        fonctions.lister_vehicules(), fonctions.lister_maintenances(), date.today()
    )


def trouver_conducteur(id_cond):
    c = fonctions.rechercher_conducteur(id_cond)
    if c is None:
        return None
    permis = []
    for q in fonctions.lister_qualifications(id_cond):
        permis.append(q["type_qualification"])
    return {**c, "qualifications": permis}


def planifier_service(date_s, heure, num_ligne, immat, id_cond):
    v = fonctions.rechercher_vehicule(immat)
    c = trouver_conducteur(id_cond)
    if v is None or c is None:
        return ["Véhicule ou conducteur introuvable"]

    erreurs = verifier_service(v, c)
    if len(erreurs) == 0:
        nouveau = fonctions.ajouter_service(date_s, heure, num_ligne, immat, id_cond)
        if nouveau is None:
            erreurs.append("Erreur pendant l'enregistrement")
    return erreurs


def lister_numeros_lignes():
    return [l["num_ligne"] for l in fonctions.lister_lignes()]


def lister_immatriculations():
    return [v["immatriculation"] for v in fonctions.lister_vehicules()]


def lister_ids_conducteurs():
    return [c["id_conducteur"] for c in fonctions.lister_conducteurs()]


def lister_services():
    return fonctions.lister_services()


def lister_quartiers():
    return [q["nom_quartier"] for q in fonctions.lister_quartiers()]


def preparer_carte(ligne="Toutes", quartier="Tous", non_pmr=False, nom=""):
    stations = fonctions.lister_stations()
    trajets = []
    codes = []
    for l in fonctions.lister_lignes():
        if ligne != "Toutes" and l["num_ligne"] != ligne:
            continue
        arrets = fonctions.lister_stations_de_ligne(l["num_ligne"])
        chemin = []
        for s in arrets:
            chemin.append([s["longitude"], s["latitude"]])
            codes.append(s["code_station"])
        couleur = [0, 100, 200] if l["type_ligne"] == "bus" else [240, 140, 0]
        trajets.append({"info": "Ligne " + l["num_ligne"], "path": chemin, "couleur": couleur})

    points = []
    for s in stations:
        if ligne != "Toutes" and s["code_station"] not in codes:
            continue
        if quartier != "Tous" and s["nom_quartier"] != quartier:
            continue
        if non_pmr and s["pmr"] == 1:
            continue
        couleur = [0, 160, 80] if s["pmr"] == 1 else [220, 40, 40]
        acces = "PMR" if s["pmr"] == 1 else "non PMR"
        info = s["nom_station"] + " - " + s["nom_quartier"] + " - " + acces
        points.append({**s, "couleur": couleur, "info": info})

    trouvee = None
    if nom:
        trouvee = rechercher_station(stations, nom)
    return points, trajets, trouvee