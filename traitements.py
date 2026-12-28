from datetime import date
import fonctions
from algos import (
    frequentation_par_ligne,
    retard_moyen_par_ligne,
    trier_lignes_par_frequentation,
    vehicules_maintenance_urgente,
    verifier_service,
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


if __name__ == "__main__":
    print(stats_frequentation())
    print(stats_retards())
    print(retard_moyen_global())