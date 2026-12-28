import sqlite3
import streamlit as st
import pandas as pd
from design import appliquer_design, entete
from fonctions import (
    lister_stations,
    lister_quartiers,
    ajouter_station,
    modifier_station,
    supprimer_station,
)

st.set_page_config(
    page_title="Stations | Réseau urbain",
    layout="wide"
)

appliquer_design()
entete("Stations", "Consultation et gestion des stations du réseau")

stations = lister_stations()
quartiers = lister_quartiers()

noms_quartiers = {
    q["id_quartier"]: q["nom_quartier"]
    for q in quartiers
}

total_stations = len(stations)
total_pmr = sum(int(s["pmr"]) for s in stations)
total_quartiers = len(set(s["id_quartier"] for s in stations))
pourcentage_pmr = total_pmr / total_stations * 100 if total_stations else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total stations", total_stations)
col2.metric("Stations PMR", total_pmr)
col3.metric("Quartiers desservis", total_quartiers)
col4.metric("Accessibilité PMR", f"{pourcentage_pmr:.1f} %")

st.divider()

st.subheader("Liste des stations")

col_recherche, col_quartier, col_pmr = st.columns([2, 1, 1])

with col_recherche:
    recherche = st.text_input(
        "Rechercher",
        placeholder="Nom ou code de station..."
    )

with col_quartier:
    filtre_quartier = st.selectbox(
        "Quartier",
        ["Tous"] + sorted(noms_quartiers.values())
    )

with col_pmr:
    filtre_pmr = st.selectbox(
        "Accessibilité",
        ["Toutes", "Accessible", "Non accessible"]
    )

stations_filtrees = stations

if recherche:
    stations_filtrees = [
        s for s in stations_filtrees
        if recherche.lower() in s["nom_station"].lower()
        or recherche.lower() in s["code_station"].lower()
    ]

if filtre_quartier != "Tous":
    stations_filtrees = [
        s for s in stations_filtrees
        if s["nom_quartier"] == filtre_quartier
    ]

if filtre_pmr == "Accessible":
    stations_filtrees = [
        s for s in stations_filtrees if s["pmr"]
    ]
elif filtre_pmr == "Non accessible":
    stations_filtrees = [
        s for s in stations_filtrees if not s["pmr"]
    ]

st.caption(f"{len(stations_filtrees)} station(s) trouvée(s)")

if stations_filtrees:
    df_stations = pd.DataFrame([
        {
            "Code": s["code_station"],
            "Station": s["nom_station"],
            "Quartier": s["nom_quartier"],
            "Latitude": round(s["latitude"], 6),
            "Longitude": round(s["longitude"], 6),
            "PMR": "Oui" if s["pmr"] else "Non",
        }
        for s in stations_filtrees
    ])

    st.dataframe(
        df_stations,
        use_container_width=True,
        hide_index=True,
        height=450
    )
else:
    st.info("Aucune station ne correspond aux critères de recherche.")

st.divider()

st.subheader("Gestion des stations")

action = st.radio(
    "Choisir une opération",
    ["Ajouter", "Modifier", "Supprimer"],
    horizontal=True
)

station = None

if action != "Ajouter":
    if not stations:
        st.info("Aucune station disponible.")
        st.stop()

    par_code = {s["code_station"]: s for s in stations}

    code = st.selectbox(
        "Sélectionner une station",
        list(par_code),
        format_func=lambda c: f"{c} — {par_code[c]['nom_station']}"
    )

    station = par_code[code]

if action == "Supprimer":
    st.warning(
        f"Vous allez supprimer la station : {station['nom_station']}."
    )

    confirmation = st.checkbox("Je confirme la suppression de cette station")

    if st.button(
        "Supprimer la station",
        type="primary",
        disabled=not confirmation
    ):
        try:
            supprimer_station(station["code_station"])
        except sqlite3.IntegrityError:
            st.error(
                "Cette station est associée à une ligne et ne peut pas être supprimée."
            )
        else:
            st.success("Station supprimée avec succès.")
            st.rerun()

    st.stop()

if not quartiers:
    st.warning("Ajoutez d'abord un quartier dans la base de données.")
    st.stop()

with st.form("form_station"):
    st.markdown(
        "#### Nouvelle station" if action == "Ajouter"
        else "#### Modifier les informations"
    )

    col1, col2 = st.columns(2)

    with col1:
        code_station = st.text_input(
            "Code de la station",
            value=station["code_station"] if station else "",
            disabled=station is not None
        )

        nom = st.text_input(
            "Nom de la station",
            value=station["nom_station"] if station else ""
        )

        ids = list(noms_quartiers)
        index = (
            ids.index(station["id_quartier"])
            if station and station["id_quartier"] in ids
            else 0
        )

        quartier = st.selectbox(
            "Quartier",
            ids,
            index=index,
            format_func=lambda i: noms_quartiers[i]
        )

    with col2:
        latitude = st.number_input(
            "Latitude",
            min_value=-90.0,
            max_value=90.0,
            value=float(station["latitude"]) if station else 34.0,
            format="%.6f"
        )

        longitude = st.number_input(
            "Longitude",
            min_value=-180.0,
            max_value=180.0,
            value=float(station["longitude"]) if station else -6.8,
            format="%.6f"
        )

        pmr = st.checkbox(
            "Accessible aux personnes à mobilité réduite",
            value=bool(station["pmr"]) if station else False
        )

    valider = st.form_submit_button(
        "Enregistrer les modifications" if action == "Modifier"
        else "Ajouter la station",
        type="primary",
        use_container_width=True
    )

if valider:
    if not code_station.strip() or not nom.strip():
        st.error("Le code et le nom de la station sont obligatoires.")
    else:
        try:
            if action == "Ajouter":
                ajouter_station(
                    code_station.strip(),
                    nom.strip(),
                    latitude,
                    longitude,
                    int(pmr),
                    quartier
                )
            else:
                modifier_station(
                    code_station,
                    nom.strip(),
                    latitude,
                    longitude,
                    int(pmr),
                    quartier
                )
        except sqlite3.IntegrityError:
            st.error("Données invalides ou code de station déjà utilisé.")
        else:
            st.success("Station enregistrée avec succès.")
            st.rerun()

st.divider()

st.caption(
    "Réseau de transport urbain de Rabat–Salé–Témara | "
    "Les valeurs d'accessibilité PMR sont simulées."
)
