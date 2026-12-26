
PRAGMA foreign_keys = ON;

-- 1. QUARTIER
CREATE TABLE IF NOT EXISTS quartier (
    id_quartier INTEGER PRIMARY KEY AUTOINCREMENT,
    nom_quartier TEXT NOT NULL UNIQUE
);

-- 2. STATION
CREATE TABLE IF NOT EXISTS station (
    code_station TEXT PRIMARY KEY,
    nom_station TEXT NOT NULL,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    pmr INTEGER NOT NULL CHECK (pmr IN (0, 1)),
    id_quartier INTEGER NOT NULL,
    FOREIGN KEY (id_quartier)
        REFERENCES quartier(id_quartier)
);

-- 3. LIGNE
CREATE TABLE IF NOT EXISTS ligne (
    num_ligne TEXT PRIMARY KEY,
    nom_ligne TEXT NOT NULL,
    type_ligne TEXT NOT NULL
        CHECK (type_ligne IN ('bus', 'tramway'))
);

-- 4. DESSERT
CREATE TABLE IF NOT EXISTS dessert (
    num_ligne TEXT NOT NULL,
    code_station TEXT NOT NULL,
    ordre_passage INTEGER NOT NULL CHECK (ordre_passage > 0),
    PRIMARY KEY (num_ligne, code_station),
    UNIQUE (num_ligne, ordre_passage),
    FOREIGN KEY (num_ligne)
        REFERENCES ligne(num_ligne),
    FOREIGN KEY (code_station)
        REFERENCES station(code_station)
);

-- 5. VEHICULE
CREATE TABLE IF NOT EXISTS vehicule (
    immatriculation TEXT PRIMARY KEY,
    type_vehicule TEXT NOT NULL
        CHECK (type_vehicule IN ('bus', 'tramway')),
    capacite INTEGER NOT NULL CHECK (capacite > 0),
    date_mise_service TEXT NOT NULL,
    etat TEXT NOT NULL
        CHECK (etat IN (
            'en service',
            'en maintenance',
            'hors service'
        ))
);

-- 6. CONDUCTEUR
CREATE TABLE IF NOT EXISTS conducteur (
    id_conducteur INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    telephone TEXT NOT NULL,
    date_embauche TEXT NOT NULL
);

-- 7. QUALIFICATION
CREATE TABLE IF NOT EXISTS qualification (
    id_conducteur INTEGER NOT NULL,
    type_qualification TEXT NOT NULL
        CHECK (type_qualification IN ('bus', 'tramway')),
    PRIMARY KEY (id_conducteur, type_qualification),
    FOREIGN KEY (id_conducteur)
        REFERENCES conducteur(id_conducteur)
);

-- 8. SERVICE
CREATE TABLE IF NOT EXISTS service (
    id_service INTEGER PRIMARY KEY AUTOINCREMENT,
    date_service TEXT NOT NULL,
    heure_service TEXT NOT NULL,
    nb_passagers INTEGER NOT NULL DEFAULT 0
        CHECK (nb_passagers >= 0),
    nb_passagers_reduction INTEGER NOT NULL DEFAULT 0
        CHECK (
            nb_passagers_reduction >= 0
            AND nb_passagers_reduction <= nb_passagers
        ),
    retard_min REAL NOT NULL DEFAULT 0
        CHECK (retard_min >= 0),
    num_ligne TEXT NOT NULL,
    immatriculation TEXT NOT NULL,
    id_conducteur INTEGER NOT NULL,
    FOREIGN KEY (num_ligne)
        REFERENCES ligne(num_ligne),
    FOREIGN KEY (immatriculation)
        REFERENCES vehicule(immatriculation),
    FOREIGN KEY (id_conducteur)
        REFERENCES conducteur(id_conducteur)
);

-- 9. INCIDENT
CREATE TABLE IF NOT EXISTS incident (
    id_incident INTEGER PRIMARY KEY AUTOINCREMENT,
    type_incident TEXT NOT NULL
        CHECK (type_incident IN (
            'panne',
            'accident',
            'travaux',
            'autre'
        )),
    description TEXT,
    statut TEXT NOT NULL DEFAULT 'declare'
        CHECK (statut IN ('declare', 'valide')),
    id_service INTEGER NOT NULL,
    FOREIGN KEY (id_service)
        REFERENCES service(id_service)
);

-- 10. MAINTENANCE
CREATE TABLE IF NOT EXISTS maintenance (
    id_maintenance INTEGER PRIMARY KEY AUTOINCREMENT,
    date_maintenance TEXT NOT NULL,
    type_maintenance TEXT NOT NULL,
    cout REAL NOT NULL CHECK (cout >= 0),
    prestataire TEXT,
    immatriculation TEXT NOT NULL,
    FOREIGN KEY (immatriculation)
        REFERENCES vehicule(immatriculation)
);
