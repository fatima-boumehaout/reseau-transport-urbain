# Q5 — Dictionnaire de données
**Projet : Réseau de transport urbain**  
**Université Abdelmalek Essaâdi — FST Tanger**  
**Année universitaire : 2026-2027**

## 1. Présentation

Le dictionnaire de données décrit les informations manipulées par le système d'information du réseau de transport urbain. Il précise pour chaque donnée son code, sa désignation, son type, son format et ses règles de gestion.

Les types de données sont définis selon le système de gestion de base de données SQLite.

## 2. Dictionnaire de données

### 2.1. Entité QUARTIER

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| id_quartier | Identifiant du quartier | INTEGER | Nombre entier | PK |
| nom_quartier | Nom du quartier | TEXT | Texte | NOT NULL, UNIQUE |

### 2.2. Entité STATION

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| code_station | Code identifiant la station | TEXT | Texte | PK |
| nom_station | Nom de la station | TEXT | Texte | NOT NULL |
| latitude | Latitude géographique de la station | REAL | Degrés décimaux | NOT NULL |
| longitude | Longitude géographique de la station | REAL | Degrés décimaux | NOT NULL |
| pmr | Indique si la station est accessible aux personnes à mobilité réduite | INTEGER | 0 ou 1 | NOT NULL, CHECK (pmr IN (0,1)) |
| id_quartier | Identifiant du quartier auquel appartient la station | INTEGER | Nombre entier | FK, NOT NULL |

### 2.3. Entité LIGNE

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| num_ligne | Numéro identifiant la ligne | TEXT | Texte | PK |
| nom_ligne | Nom de la ligne | TEXT | Texte | NOT NULL |
| type_ligne | Type de transport de la ligne | TEXT | bus ou tramway | NOT NULL, CHECK (type_ligne IN ('bus','tramway')) |

### 2.4. Entité DESSERT

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| num_ligne | Numéro de la ligne desservant la station | TEXT | Texte | PK composée, FK |
| code_station | Code de la station desservie | TEXT | Texte | PK composée, FK |
| ordre_passage | Position de la station dans le parcours de la ligne | INTEGER | Nombre entier | NOT NULL, CHECK (ordre_passage > 0), UNIQUE par ligne |

**Remarque :** DESSERT est une table associative entre LIGNE et STATION. Sa clé primaire est composée de num_ligne et code_station. L'ordre de passage permet de déterminer la succession des stations sur une ligne.

### 2.5. Entité VEHICULE

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| immatriculation | Numéro d'immatriculation du véhicule | TEXT | Texte | PK |
| type_vehicule | Type du véhicule | TEXT | bus ou tramway | NOT NULL, CHECK |
| capacite | Capacité maximale du véhicule en passagers | INTEGER | Nombre entier | NOT NULL, CHECK (capacite > 0) |
| date_mise_service | Date de mise en service du véhicule | TEXT | AAAA-MM-JJ | NOT NULL |
| etat | État actuel du véhicule | TEXT | en service, en maintenance ou hors service | NOT NULL, CHECK |

### 2.6. Entité CONDUCTEUR

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| id_conducteur | Identifiant du conducteur | INTEGER | Nombre entier | PK |
| nom | Nom du conducteur | TEXT | Texte | NOT NULL |
| prenom | Prénom du conducteur | TEXT | Texte | NOT NULL |
| telephone | Numéro de téléphone du conducteur | TEXT | Texte | NOT NULL |
| date_embauche | Date d'embauche du conducteur | TEXT | AAAA-MM-JJ | NOT NULL |

### 2.7. Entité QUALIFICATION

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| id_conducteur | Identifiant du conducteur concerné | INTEGER | Nombre entier | PK composée, FK |
| type_qualification | Type de véhicule pour lequel le conducteur est qualifié | TEXT | bus ou tramway | PK composée, CHECK |

**Remarque :** QUALIFICATION est une table associative permettant d'enregistrer plusieurs qualifications pour un même conducteur.

### 2.8. Entité SERVICE

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| id_service | Identifiant du service | INTEGER | Nombre entier | PK |
| date_service | Date de réalisation du service | TEXT | AAAA-MM-JJ | NOT NULL |
| heure_service | Heure de réalisation du service | TEXT | HH:MM | NOT NULL |
| num_ligne | Numéro de la ligne concernée | TEXT | Texte | FK, NOT NULL |
| immatriculation | Immatriculation du véhicule affecté | TEXT | Texte | FK, NOT NULL |
| id_conducteur | Identifiant du conducteur affecté | INTEGER | Nombre entier | FK, NOT NULL |
| nb_passagers | Nombre total de passagers transportés | INTEGER | Nombre entier | NOT NULL, CHECK (nb_passagers >= 0) |
| nb_passagers_reduction | Nombre de passagers ayant utilisé une carte de réduction | INTEGER | Nombre entier | NOT NULL, DEFAULT 0, CHECK (nb_passagers_reduction >= 0 et nb_passagers_reduction <= nb_passagers) |
| retard_min | Retard enregistré en minutes | INTEGER | Nombre entier | NOT NULL, DEFAULT 0, CHECK (retard_min >= 0) |

**Remarque :** nb_passagers_reduction permet de connaître le nombre de passagers ayant bénéficié d'une réduction pendant un service. Le nombre de passagers au tarif normal est calculé par différence entre le nombre total de passagers et le nombre de passagers bénéficiant d'une réduction.

### 2.9. Entité INCIDENT

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| id_incident | Identifiant de l'incident | INTEGER | Nombre entier | PK |
| id_service | Identifiant du service concerné | INTEGER | Nombre entier | FK, NOT NULL |
| type_incident | Nature de l'incident | TEXT | panne, accident, travaux ou autre | NOT NULL, CHECK |
| description | Description détaillée de l'incident | TEXT | Texte | NOT NULL |
| statut | État de validation du rapport d'incident | TEXT | declare ou valide | NOT NULL, CHECK |

### 2.10. Entité MAINTENANCE

| Code | Désignation | Type | Format | Règle / Contrainte |
|---|---|---|---|---|
| id_maintenance | Identifiant de l'opération de maintenance | INTEGER | Nombre entier | PK |
| immatriculation | Immatriculation du véhicule concerné | TEXT | Texte | FK, NOT NULL |
| date_maintenance | Date de l'opération de maintenance | TEXT | AAAA-MM-JJ | NOT NULL |
| type_maintenance | Nature de l'opération de maintenance | TEXT | Texte | NOT NULL |
| cout | Coût de l'opération de maintenance | REAL | Valeur monétaire | NOT NULL, CHECK (cout >= 0) |
| prestataire | Nom du prestataire chargé de la maintenance | TEXT | Texte | NOT NULL |

## 3. Conventions et règles générales

### 3.1. Types de données

| Type | Signification |
|---|---|
| INTEGER | Nombre entier |
| REAL | Nombre réel |
| TEXT | Chaîne de caractères |

### 3.2. Formats

- Dates : AAAA-MM-JJ.
- Heures : HH:MM.
- Valeurs booléennes : 0 (non) et 1 (oui).
- Types de transport : bus ou tramway.
- États des véhicules : en service, en maintenance ou hors service.
- Statuts des incidents : declare ou valide.

### 3.3. Contraintes d'intégrité

- PK (Primary Key) : identifie chaque enregistrement de manière unique.
- FK (Foreign Key) : assure la relation entre deux tables.
- NOT NULL : indique qu'une donnée est obligatoire.
- UNIQUE : interdit les valeurs en double.
- CHECK : limite les valeurs autorisées selon une règle définie.
- DEFAULT : définit une valeur par défaut lorsqu'aucune valeur n'est fournie.

## 4. Exploitation des données pour les statistiques

Les données enregistrées permettent de produire plusieurs indicateurs de suivi du réseau :

| Indicateur | Données utilisées |
|---|---|
| Nombre de stations par quartier | STATION, QUARTIER |
| Fréquentation par ligne | SERVICE, LIGNE, nb_passagers |
| Retard moyen par ligne | SERVICE, LIGNE, retard_min |
| Nombre de services par ligne | SERVICE, LIGNE |
| Nombre de passagers par jour | SERVICE, date_service, nb_passagers |
| Nombre de passagers utilisant une réduction | SERVICE, nb_passagers_reduction |
| Véhicules par état | VEHICULE, etat |
| Incidents par type et par ligne | INCIDENT, SERVICE, LIGNE |
| Coût total de maintenance par type de véhicule | MAINTENANCE, VEHICULE |
| Pourcentage de stations accessibles PMR | STATION, pmr |

Ces indicateurs sont calculés à partir des données enregistrées dans les tables, sans nécessiter de nouvelles colonnes supplémentaires.

## 5. Conclusion

Le dictionnaire de données constitue une référence pour la conception du MCD, du MLD et la création de la base de données. Il permet d'assurer la cohérence des informations, de définir les contraintes d'intégrité et de faciliter le développement des fonctionnalités de gestion et de statistiques du réseau de transport urbain.