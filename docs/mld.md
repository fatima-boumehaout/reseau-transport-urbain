# Modèle Logique de Données (MLD)

```text
QUARTIER (
    #id_quartier,
    nom_quartier
)

STATION (
    #code_station,
    nom_station,
    latitude,
    longitude,
    pmr,
    id_quartier*
)

LIGNE (
    #num_ligne,
    nom_ligne,
    type_ligne
)

DESSERT (
    #num_ligne*,
    #code_station*,
    ordre_passage
)

VEHICULE (
    #immatriculation,
    type_vehicule,
    capacite,
    date_mise_service,
    etat
)

CONDUCTEUR (
    #id_conducteur,
    nom,
    prenom,
    telephone,
    date_embauche
)

QUALIFICATION (
    #id_conducteur*,
    #type_qualification
)

SERVICE (
    #id_service,
    date_service,
    heure_service,
    nb_passagers,
    nb_passagers_reduction,
    retard_min,
    num_ligne*,
    immatriculation*,
    id_conducteur*
)

INCIDENT (
    #id_incident,
    type_incident,
    description,
    statut,
    id_service*
)

MAINTENANCE (
    #id_maintenance,
    date_maintenance,
    type_maintenance,
    cout,
    prestataire,
    immatriculation*
)
```

**Légende :** `#` clé primaire (PK) — `*` clé étrangère (FK).