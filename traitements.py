from datetime import date
from donnees_test import service, vehicules, maintenance, conducteur, qualification, lignes
from algos import (
    frequentation_par_ligne,
    retard_moyen_par_ligne,
    trier_lignes_par_frequentation,
    vehicules_maintenance_urgente,
    verifier_service,
)


def stats_frequentation():
    return trier_lignes_par_frequentation(frequentation_par_ligne(service))


def stats_retards():
    return retard_moyen_par_ligne(service)


def retard_moyen_global():
    if len(service) == 0:
        return 0
    total = 0
    for s in service:
        total = total + s["retard_min"]
    return total / len(service)


def vehicules_urgents():
    return vehicules_maintenance_urgente(vehicules, maintenance, date.today())


def trouver_vehicule(immat):
    for v in vehicules:
        if v["immatriculation"] == immat:
            return v
    return None


def trouver_conducteur(id_cond):
    for c in conducteur:
        if c["id_conducteur"] == id_cond:
            permis = []
            for q in qualification:
                if q["id_conducteur"] == id_cond:
                    permis.append(q["type_qualification"])
            return {**c, "qualifications": permis}
    return None


def planifier_service(date_s, heure, num_ligne, immat, id_cond):
    v = trouver_vehicule(immat)
    c = trouver_conducteur(id_cond)
    if v is None or c is None:
        return ["Véhicule ou conducteur introuvable"]

    erreurs = verifier_service(v, c)
    if len(erreurs) == 0:
        service.append({
            "id_service": len(service) + 1,
            "date_service": date_s,
            "heure_service": heure,
            "num_ligne": num_ligne,
            "immatriculation": immat,
            "id_conducteur": id_cond,
            "nb_passagers": 0,
            "retard_min": 0,
        })
    return erreurs


def lister_numeros_lignes():
    return [l["num_ligne"] for l in lignes]


def lister_immatriculations():
    return [v["immatriculation"] for v in vehicules]


def lister_ids_conducteurs():
    return [c["id_conducteur"] for c in conducteur]


def lister_services():
    return service


if __name__ == "__main__":
    print(stats_frequentation())
    print(stats_retards())
    print(retard_moyen_global())