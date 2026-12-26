from datetime import date
def rechercher_station(stations, nom):
    for s in stations:
        if s["nom_station"].lower() == nom.lower():
            return s
    return None

# en peut supprimer ce teste apres car t il n'importe rien d'Ouarda. Les fonctions travaillent avec la liste qu'on leur donne.


def frequentation_par_ligne(services):
    totaux = {}
    for s in services:
        ligne = s["num_ligne"]
        totaux[ligne] = totaux.get(ligne, 0) + s["nb_passagers"]
    return totaux


def retard_moyen_par_ligne(services):
    sommes = {}
    compteurs = {}
    for s in services:
        ligne = s["num_ligne"]
        sommes[ligne] = sommes.get(ligne, 0) + s["retard_min"]
        compteurs[ligne] = compteurs.get(ligne, 0) + 1

    moyennes = {}
    for ligne in sommes:
        moyennes[ligne] = sommes[ligne] / compteurs[ligne]
    return moyennes


def trier_lignes_par_frequentation(freq):
    liste = list(freq.items())
    for i in range(len(liste)):
        maxi = i
        for j in range(i + 1, len(liste)):
            if liste[j][1] > liste[maxi][1]:
                maxi = j
        liste[i], liste[maxi] = liste[maxi], liste[i]
    return liste  

def vehicules_maintenance_urgente(vehicules, maintenances, aujourdhui):
    dernieres = {}
    for m in maintenances:
        immat = m["immatriculation"]
        d = date.fromisoformat(m["date_maintenance"])
        if immat not in dernieres or d > dernieres[immat]:
            dernieres[immat] = d

    urgents = []
    for v in vehicules:
        immat = v["immatriculation"]
        raison = None
        if v["etat"] == "hors service":
            raison = "hors service"
        elif immat not in dernieres:
            raison = "aucune maintenance"
        elif (aujourdhui - dernieres[immat]).days > 365:
            raison = "maintenance de plus de 12 mois"

        if raison:
            urgents.append({**v, "raison": raison})
    return urgents

def verifier_service(vehicule, conducteur):
    erreurs = []
    if vehicule["etat"] != "en service":
        erreurs.append("Le véhicule n'est pas en service")
    if vehicule["type_vehicule"] not in conducteur["qualifications"]:
        erreurs.append("Le conducteur n'est pas qualifié")
    return erreurs

#  Ce bloc est seulement pour le test et l'application ne l'exécute pas
if __name__ == "__main__":
    from donnees_test import stations
    from donnees_test import service
    from donnees_test import vehicules
    print(rechercher_station(stations, stations[0]["nom_station"].upper()))
    print(rechercher_station(stations, "Mars"))

    print(frequentation_par_ligne(service))
    print(retard_moyen_par_ligne(service))
    print(trier_lignes_par_frequentation(frequentation_par_ligne(service)))

    for v in vehicules_maintenance_urgente(vehicules, [], date.today()):
        print(v["immatriculation"], ":", v["raison"])

    bus_ok = {"type_vehicule": "bus", "etat": "en service"}
    bus_panne = {"type_vehicule": "bus", "etat": "en maintenance"}
    chauffeur_bus = {"qualifications": ["bus"]}
    chauffeur_tram = {"qualifications": ["tramway"]}

    print(verifier_service(bus_ok, chauffeur_bus))
    print(verifier_service(bus_panne, chauffeur_bus))
    print(verifier_service(bus_ok, chauffeur_tram))
    print(verifier_service(bus_panne, chauffeur_tram))