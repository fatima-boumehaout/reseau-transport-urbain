import sqlite3
import streamlit as st

from fonctions import (
    lister_stations,
    lister_quartiers,
    ajouter_station,
    modifier_station,
    supprimer_station,
)

st.title("Gestion des stations")

stations = lister_stations()
quartiers = lister_quartiers()

noms_quartiers = {
    q["id_quartier"]: q["nom_quartier"]
    for q in quartiers
}

st.metric("Nombre de stations", len(stations))

recherche = st.text_input("Rechercher une station")

stations_filtrees = [
    s for s in stations
    if recherche.lower() in s["nom_station"].lower()
]

st.dataframe(
    [
        {
            "Code": s["code_station"],
            "Station": s["nom_station"],
            "Quartier": s["nom_quartier"],
            "Latitude": s["latitude"],
            "Longitude": s["longitude"],
            "PMR": "Oui" if s["pmr"] else "Non",
        }
        for s in stations_filtrees
    ],
    use_container_width=True,
    hide_index=True,
)

action = st.radio(
    "Action",
    ["Ajouter", "Modifier", "Supprimer"],
    horizontal=True,
)

station = None

if action != "Ajouter":
    if not stations:
        st.info("Aucune station disponible.")
        st.stop()

    par_code = {s["code_station"]: s for s in stations}
    code = st.selectbox(
        "Choisir une station",
        list(par_code),
        format_func=lambda c: f"{c} — {par_code[c]['nom_station']}",
    )
    station = par_code[code]

if action == "Supprimer":
    confirmation = st.checkbox("Confirmer la suppression")
    if st.button("Supprimer", disabled=not confirmation):
        try:
            supprimer_station(station["code_station"])
        except sqlite3.IntegrityError:
            st.error("Cette station est liée à une ligne et ne peut pas être supprimée.")
        else:
            st.success("Station supprimée.")
            st.rerun()
    st.stop()

if not quartiers:
    st.warning("Ajoute d'abord un quartier dans la base.")
    st.stop()

with st.form("form_station"):
    code_station = st.text_input(
        "Code",
        value=station["code_station"] if station else "",
        disabled=station is not None,
    )
    nom = st.text_input(
        "Nom",
        value=station["nom_station"] if station else "",
    )
    latitude = st.number_input(
        "Latitude",
        min_value=-90.0,
        max_value=90.0,
        value=float(station["latitude"]) if station else 34.0,
        format="%.6f",
    )
    longitude = st.number_input(
        "Longitude",
        min_value=-180.0,
        max_value=180.0,
        value=float(station["longitude"]) if station else -6.8,
        format="%.6f",
    )
    ids = list(noms_quartiers)
    index = ids.index(station["id_quartier"]) if station else 0
    quartier = st.selectbox(
        "Quartier",
        ids,
        index=index,
        format_func=lambda i: noms_quartiers[i],
    )
    pmr = st.checkbox(
        "Accessible aux PMR",
        value=bool(station["pmr"]) if station else False,
    )
    valider = st.form_submit_button("Enregistrer")

if valider:
    if not code_station.strip() or not nom.strip():
        st.error("Le code et le nom sont obligatoires.")
    else:
        try:
            if action == "Ajouter":
                ajouter_station(
                    code_station.strip(), nom.strip(),
                    latitude, longitude, int(pmr), quartier,
                )
            else:
                modifier_station(
                    code_station, nom.strip(),
                    latitude, longitude, int(pmr), quartier,
                )
        except sqlite3.IntegrityError:
            st.error("Données invalides ou code déjà utilisé.")
        else:
            st.success("Station enregistrée.")
            st.rerun()