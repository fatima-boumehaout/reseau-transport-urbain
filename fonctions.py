
from bd import inserer, executer_requete, lire_tout, lire_un


def lister_quartiers():
    return lire_tout("""
        SELECT *
        FROM quartier
        ORDER BY nom_quartier
    """)


def ajouter_quartier(nom_quartier):
    return inserer("""
        INSERT INTO quartier (nom_quartier)
        VALUES (?)
    """, (nom_quartier,))


def modifier_quartier(id_quartier, nouveau_nom):
    return executer_requete("""
        UPDATE quartier
        SET nom_quartier = ?
        WHERE id_quartier = ?
    """, (nouveau_nom, id_quartier))


def supprimer_quartier(id_quartier):
    return executer_requete("""
        DELETE FROM quartier
        WHERE id_quartier = ?
    """, (id_quartier,))


def lister_stations():
    return lire_tout("""
        SELECT s.*, q.nom_quartier
        FROM station s
        JOIN quartier q ON s.id_quartier = q.id_quartier
        ORDER BY s.nom_station
    """)


def rechercher_station(nom):
    return lire_un("""
        SELECT *
        FROM station
        WHERE LOWER(nom_station) = LOWER(?)
    """, (nom,))


def ajouter_station(code_station, nom_station, latitude, longitude, pmr, id_quartier):
    return inserer("""
        INSERT INTO station
        (code_station, nom_station, latitude, longitude, pmr, id_quartier)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (code_station, nom_station, latitude, longitude, pmr, id_quartier))


def modifier_station(code_station, nom_station, latitude, longitude, pmr, id_quartier):
    return executer_requete("""
        UPDATE station
        SET nom_station = ?, latitude = ?, longitude = ?,
            pmr = ?, id_quartier = ?
        WHERE code_station = ?
    """, (nom_station, latitude, longitude, pmr, id_quartier, code_station))


def supprimer_station(code_station):
    return executer_requete("""
        DELETE FROM station
        WHERE code_station = ?
    """, (code_station,))


def lister_lignes():
    return lire_tout("""
        SELECT *
        FROM ligne
        ORDER BY num_ligne
    """)


def ajouter_ligne(num_ligne, nom_ligne, type_ligne):
    return inserer("""
        INSERT INTO ligne (num_ligne, nom_ligne, type_ligne)
        VALUES (?, ?, ?)
    """, (num_ligne, nom_ligne, type_ligne))


def modifier_ligne(num_ligne, nouveau_nom, nouveau_type):
    return executer_requete("""
        UPDATE ligne
        SET nom_ligne = ?, type_ligne = ?
        WHERE num_ligne = ?
    """, (nouveau_nom, nouveau_type, num_ligne))


def supprimer_ligne(num_ligne):
    return executer_requete("""
        DELETE FROM ligne
        WHERE num_ligne = ?
    """, (num_ligne,))


def lister_vehicules():
    return lire_tout("""
        SELECT *
        FROM vehicule
        ORDER BY immatriculation
    """)


def rechercher_vehicule(immatriculation):
    return lire_un("""
        SELECT *
        FROM vehicule
        WHERE immatriculation = ?
    """, (immatriculation,))


def ajouter_vehicule(immatriculation, type_vehicule, capacite, date_mise_service, etat):
    return inserer("""
        INSERT INTO vehicule
        (immatriculation, type_vehicule, capacite, date_mise_service, etat)
        VALUES (?, ?, ?, ?, ?)
    """, (immatriculation, type_vehicule, capacite, date_mise_service, etat))


def modifier_vehicule(immatriculation, type_vehicule, capacite, date_mise_service, etat):
    return executer_requete("""
        UPDATE vehicule
        SET type_vehicule = ?, capacite = ?,
            date_mise_service = ?, etat = ?
        WHERE immatriculation = ?
    """, (type_vehicule, capacite, date_mise_service, etat, immatriculation))


def modifier_etat_vehicule(immatriculation, nouvel_etat):
    return executer_requete("""
        UPDATE vehicule
        SET etat = ?
        WHERE immatriculation = ?
    """, (nouvel_etat, immatriculation))


def supprimer_vehicule(immatriculation):
    return executer_requete("""
        DELETE FROM vehicule
        WHERE immatriculation = ?
    """, (immatriculation,))


def lister_conducteurs():
    return lire_tout("""
        SELECT *
        FROM conducteur
        ORDER BY nom, prenom
    """)


def rechercher_conducteur(id_conducteur):
    return lire_un("""
        SELECT *
        FROM conducteur
        WHERE id_conducteur = ?
    """, (id_conducteur,))


def ajouter_conducteur(nom, prenom, telephone, date_embauche):
    return inserer("""
        INSERT INTO conducteur
        (nom, prenom, telephone, date_embauche)
        VALUES (?, ?, ?, ?)
    """, (nom, prenom, telephone, date_embauche))


def modifier_conducteur(id_conducteur, nom, prenom, telephone, date_embauche):
    return executer_requete("""
        UPDATE conducteur
        SET nom = ?, prenom = ?, telephone = ?, date_embauche = ?
        WHERE id_conducteur = ?
    """, (nom, prenom, telephone, date_embauche, id_conducteur))


def supprimer_conducteur(id_conducteur):
    return executer_requete("""
        DELETE FROM conducteur
        WHERE id_conducteur = ?
    """, (id_conducteur,))


def lister_qualifications(id_conducteur):
    return lire_tout("""
        SELECT type_qualification
        FROM qualification
        WHERE id_conducteur = ?
    """, (id_conducteur,))


def ajouter_qualification(id_conducteur, type_qualification):
    return inserer("""
        INSERT INTO qualification (id_conducteur, type_qualification)
        VALUES (?, ?)
    """, (id_conducteur, type_qualification))


def supprimer_qualification(id_conducteur, type_qualification):
    return executer_requete("""
        DELETE FROM qualification
        WHERE id_conducteur = ? AND type_qualification = ?
    """, (id_conducteur, type_qualification))


def lister_services():
    return lire_tout("""
        SELECT s.*, l.nom_ligne, v.type_vehicule,
               c.nom, c.prenom
        FROM service s
        JOIN ligne l ON s.num_ligne = l.num_ligne
        JOIN vehicule v ON s.immatriculation = v.immatriculation
        JOIN conducteur c ON s.id_conducteur = c.id_conducteur
        ORDER BY s.date_service DESC, s.heure_service
    """)


def rechercher_service(id_service):
    return lire_un("""
        SELECT *
        FROM service
        WHERE id_service = ?
    """, (id_service,))


def ajouter_service(date_service, heure_service, num_ligne,
                    immatriculation, id_conducteur,
                    nb_passagers=0, nb_passagers_reduction=0,
                    retard_min=0):
    return inserer("""
        INSERT INTO service
        (date_service, heure_service, num_ligne, immatriculation,
         id_conducteur, nb_passagers, nb_passagers_reduction, retard_min)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (date_service, heure_service, num_ligne, immatriculation,
          id_conducteur, nb_passagers, nb_passagers_reduction, retard_min))


def modifier_service(id_service, date_service, heure_service, num_ligne,
                     immatriculation, id_conducteur, nb_passagers,
                     nb_passagers_reduction, retard_min):
    return executer_requete("""
        UPDATE service
        SET date_service = ?, heure_service = ?, num_ligne = ?,
            immatriculation = ?, id_conducteur = ?, nb_passagers = ?,
            nb_passagers_reduction = ?, retard_min = ?
        WHERE id_service = ?
    """, (date_service, heure_service, num_ligne, immatriculation,
          id_conducteur, nb_passagers, nb_passagers_reduction,
          retard_min, id_service))


def supprimer_service(id_service):
    return executer_requete("""
        DELETE FROM service
        WHERE id_service = ?
    """, (id_service,))


def lister_incidents():
    return lire_tout("""
        SELECT i.*, s.date_service, s.heure_service, s.num_ligne
        FROM incident i
        JOIN service s ON i.id_service = s.id_service
        ORDER BY i.id_incident DESC
    """)


def rechercher_incident(id_incident):
    return lire_un("""
        SELECT *
        FROM incident
        WHERE id_incident = ?
    """, (id_incident,))


def ajouter_incident(type_incident, description, statut, id_service):
    return inserer("""
        INSERT INTO incident
        (type_incident, description, statut, id_service)
        VALUES (?, ?, ?, ?)
    """, (type_incident, description, statut, id_service))


def modifier_incident(id_incident, type_incident, description, statut, id_service):
    return executer_requete("""
        UPDATE incident
        SET type_incident = ?, description = ?,
            statut = ?, id_service = ?
        WHERE id_incident = ?
    """, (type_incident, description, statut, id_service, id_incident))


def supprimer_incident(id_incident):
    return executer_requete("""
        DELETE FROM incident
        WHERE id_incident = ?
    """, (id_incident,))


def lister_maintenances():
    return lire_tout("""
        SELECT m.*, v.type_vehicule, v.etat
        FROM maintenance m
        JOIN vehicule v ON m.immatriculation = v.immatriculation
        ORDER BY m.date_maintenance DESC
    """)


def rechercher_maintenance(id_maintenance):
    return lire_un("""
        SELECT *
        FROM maintenance
        WHERE id_maintenance = ?
    """, (id_maintenance,))


def ajouter_maintenance(immatriculation, date_maintenance,
                        type_maintenance, cout, prestataire):
    return inserer("""
        INSERT INTO maintenance
        (immatriculation, date_maintenance, type_maintenance, cout, prestataire)
        VALUES (?, ?, ?, ?, ?)
    """, (immatriculation, date_maintenance, type_maintenance, cout, prestataire))


def modifier_maintenance(id_maintenance, immatriculation,
                         date_maintenance, type_maintenance, cout, prestataire):
    return executer_requete("""
        UPDATE maintenance
        SET immatriculation = ?, date_maintenance = ?,
            type_maintenance = ?, cout = ?, prestataire = ?
        WHERE id_maintenance = ?
    """, (immatriculation, date_maintenance, type_maintenance,
          cout, prestataire, id_maintenance))


def supprimer_maintenance(id_maintenance):
    return executer_requete("""
        DELETE FROM maintenance
        WHERE id_maintenance = ?
    """, (id_maintenance,))


def total_passagers():
    resultat = lire_un("""
        SELECT COALESCE(SUM(nb_passagers), 0) AS total
        FROM service
    """)
    return resultat["total"]


def total_passagers_reduction():
    resultat = lire_un("""
        SELECT COALESCE(SUM(nb_passagers_reduction), 0) AS total
        FROM service
    """)
    return resultat["total"]


def nombre_services_par_ligne():
    return lire_tout("""
        SELECT num_ligne, COUNT(*) AS nombre_services
        FROM service
        GROUP BY num_ligne
    """)


def frequentation_par_ligne():
    return lire_tout("""
        SELECT num_ligne, SUM(nb_passagers) AS total_passagers
        FROM service
        GROUP BY num_ligne
    """)


def retard_moyen_par_ligne():
    return lire_tout("""
        SELECT num_ligne, AVG(retard_min) AS retard_moyen
        FROM service
        GROUP BY num_ligne
    """)


def pourcentage_stations_pmr():
    resultat = lire_un("""
        SELECT COUNT(*) AS total, SUM(pmr) AS accessibles
        FROM station
    """)

    if resultat["total"] == 0:
        return 0

    return resultat["accessibles"] * 100 / resultat["total"]

    #fonction qui donne les stations d'une ligne dans l'ordre
def lister_stations_de_ligne(num_ligne):
    return lire_tout("""
        SELECT s.*, d.ordre_passage
        FROM dessert d
        JOIN station s ON s.code_station = d.code_station
        WHERE d.num_ligne = ?
        ORDER BY d.ordre_passage
    """, (num_ligne,))