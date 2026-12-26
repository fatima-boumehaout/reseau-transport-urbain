
quartiers = [
    {"id_quartier": 1, "nom_quartier": "Agdal"},
    {"id_quartier": 2, "nom_quartier": "Hassan"},
]



stations = [
    {
        "code_station": "S1",
        "nom_station": "Station A",
        "latitude": 34.020,
        "longitude": -6.840,
        "pmr": 1,
        "id_quartier": 1
    },
    {
        "code_station": "S2",
        "nom_station": "Station B",
        "latitude": 34.015,
        "longitude": -6.835,
        "pmr": 0,
        "id_quartier": 1
    },
    {
        "code_station": "S3",
        "nom_station": "Station C",
        "latitude": 34.025,
        "longitude": -6.830,
        "pmr": 1,
        "id_quartier": 2
    },
]



lignes = [
    {
        "num_ligne": "1",
        "nom_ligne": "Tram test",
        "type_ligne": "tramway"
    },
    {
        "num_ligne": "2",
        "nom_ligne": "Bus test",
        "type_ligne": "bus"
    },
]



dessert = [
    {"num_ligne": "1", "code_station": "S1", "ordre_passage": 1},
    {"num_ligne": "1", "code_station": "S2", "ordre_passage": 2},
    {"num_ligne": "1", "code_station": "S3", "ordre_passage": 3},
    {"num_ligne": "2", "code_station": "S3", "ordre_passage": 1},
    {"num_ligne": "2", "code_station": "S1", "ordre_passage": 2},
]



vehicules = [
    {
        "immatriculation": "V1",
        "type_vehicule": "bus",
        "capacite": 60,
        "date_mise_service": "2022-01-10",
        "etat": "en service"
    },
    {
        "immatriculation": "V2",
        "type_vehicule": "bus",
        "capacite": 60,
        "date_mise_service": "2021-03-15",
        "etat": "hors service"
    },
    {
        "immatriculation": "V3",
        "type_vehicule": "bus",
        "capacite": 60,
        "date_mise_service": "2023-05-20",
        "etat": "en service"
    },
    {
        "immatriculation": "V4",
        "type_vehicule": "tramway",
        "capacite": 200,
        "date_mise_service": "2020-09-01",
        "etat": "en service"
    },
    {
        "immatriculation": "V5",
        "type_vehicule": "tramway",
        "capacite": 200,
        "date_mise_service": "2020-09-01",
        "etat": "en maintenance"
    },
]



conducteur = [
    {
        "id_conducteur": 1,
        "nom": "Test1",
        "prenom": "A",
        "telephone": "0600000001",
        "date_embauche": "2020-01-01"
    },
    {
        "id_conducteur": 2,
        "nom": "Test2",
        "prenom": "B",
        "telephone": "0600000002",
        "date_embauche": "2021-01-01"
    },
]




qualification = [
    {"id_conducteur": 1, "type_qualification": "bus"},
    {"id_conducteur": 1, "type_qualification": "tramway"},
    {"id_conducteur": 2, "type_qualification": "bus"},
]



service = [
    {
        "id_service": 1,
        "date_service": "2026-12-20",
        "heure_service": "08:00",
        "num_ligne": "1",
        "immatriculation": "V4",
        "id_conducteur": 1,
        "nb_passagers": 120,
        "nb_passagers_reduction": 20,
        "retard_min": 5
    },
    {
        "id_service": 2,
        "date_service": "2026-12-20",
        "heure_service": "10:00",
        "num_ligne": "1",
        "immatriculation": "V4",
        "id_conducteur": 1,
        "nb_passagers": 80,
        "nb_passagers_reduction": 10,
        "retard_min": 0
    },
    {
        "id_service": 3,
        "date_service": "2026-12-20",
        "heure_service": "09:00",
        "num_ligne": "2",
        "immatriculation": "V1",
        "id_conducteur": 2,
        "nb_passagers": 40,
        "nb_passagers_reduction": 5,
        "retard_min": 10
    },
]



incident = [
    {
        "id_incident": 1,
        "id_service": 3,
        "type_incident": "panne",
        "description": "Panne moteur",
        "statut": "declare"
    },
]



maintenance = [
    {
        "id_maintenance": 1,
        "immatriculation": "V1",
        "date_maintenance": "2026-10-01",
        "type_maintenance": "revision",
        "cout": 1500,
        "prestataire": "Garage test"
    },
    {
        "id_maintenance": 2,
        "immatriculation": "V2",
        "date_maintenance": "2026-09-01",
        "type_maintenance": "moteur",
        "cout": 4000,
        "prestataire": "Garage test"
    },
    {
        "id_maintenance": 3,
        "immatriculation": "V4",
        "date_maintenance": "2025-10-15",
        "type_maintenance": "revision",
        "cout": 3000,
        "prestataire": "Garage test"
    },
    {
        "id_maintenance": 4,
        "immatriculation": "V5",
        "date_maintenance": "2026-12-01",
        "type_maintenance": "freins",
        "cout": 2500,
        "prestataire": "Garage test"
    },
]


print("Donnees de test chargees sans erreur")
