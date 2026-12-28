class Vehicule:
    def __init__(self, immatriculation, capacite, etat):
        self.immatriculation = immatriculation
        self.capacite = capacite
        self.etat = etat

    def afficher(self):
        print("Vehicule :", self)

    def __str__(self):
        return f"{self.immatriculation} - {self.capacite} places - {self.etat}"


class Bus(Vehicule):
    def afficher(self):
        print("Bus :", self)


class Tramway(Vehicule):
    def afficher(self):
        print("Tramway :", self)


def construire_vehicules(lignes):
    vehicules = []
    for v in lignes:
        if v["type_vehicule"] == "bus":
            objet = Bus(v["immatriculation"], v["capacite"], v["etat"])
        else:
            objet = Tramway(v["immatriculation"], v["capacite"], v["etat"])
        vehicules.append(objet)
    return vehicules


def charger_vehicules():
    import fonctions  # fichier d'Ouarda
    return construire_vehicules(fonctions.lister_vehicules())
''''
 Quand le fichier d'Ouarda sera prêt en va modifier pour tester avec les vraies données
if __name__ == "__main__":
    for v in charger_vehicules():
        v.afficher()
 ''''
 
if __name__ == "__main__":
    from donnees_test import vehicules

    for v in construire_vehicules(vehicules):
        v.afficher()