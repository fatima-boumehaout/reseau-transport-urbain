
import streamlit as st
import pandas as pd

from fonctions import (
    lister_stations,
    lister_vehicules,
    lister_lignes,
    lister_services,
    total_passagers,
    total_passagers_reduction,
    pourcentage_stations_pmr,
    frequentation_par_ligne,
    retard_moyen_par_ligne,
    nombre_services_par_ligne,
)

st.title("Tableau de bord")
st.write("Vue générale du réseau de transport urbain de Rabat–Salé–Témara")

# Récupération des données
stations = lister_stations()
vehicules = lister_vehicules()
lignes = lister_lignes()
services = lister_services()

passagers = total_passagers()
passagers_reduction = total_passagers_reduction()
pourcentage_pmr = pourcentage_stations_pmr()

frequentation = frequentation_par_ligne()
retards = retard_moyen_par_ligne()
services_par_ligne = nombre_services_par_ligne()

# Indicateurs principaux
st.subheader("Indicateurs généraux")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Stations", len(stations))
col2.metric("Lignes", len(lignes))
col3.metric("Véhicules", len(vehicules))
col4.metric("Services", len(services))

col5, col6, col7, col8 = st.columns(4)

col5.metric("Total passagers", f"{passagers:,}".replace(",", " "))
col6.metric("Passagers avec réduction", f"{passagers_reduction:,}".replace(",", " "))
col7.metric("Accessibilité PMR", f"{pourcentage_pmr:.1f} %")
col8.metric(
    "Retard moyen",
    f"{sum(r['retard_moyen'] or 0 for r in retards) / len(retards):.1f} min"
    if retards else "0 min"
)

st.divider()

# Fréquentation par ligne
st.subheader("Fréquentation par ligne")

noms_lignes = {
    ligne["num_ligne"]: ligne["nom_ligne"]
    for ligne in lignes
}

if frequentation:
    df_frequentation = pd.DataFrame([
        {
            "Ligne": noms_lignes.get(r["num_ligne"], str(r["num_ligne"])),
            "Passagers": r["total_passagers"] or 0,
        }
        for r in frequentation
    ])

    st.bar_chart(
        df_frequentation.set_index("Ligne"),
        y="Passagers",
    )
else:
    st.info("Aucune donnée de fréquentation disponible.")

st.divider()

# Retards par ligne
st.subheader("Retard moyen par ligne")

if retards:
    df_retards = pd.DataFrame([
        {
            "Ligne": noms_lignes.get(r["num_ligne"], str(r["num_ligne"])),
            "Retard moyen (min)": round(r["retard_moyen"] or 0, 2),
        }
        for r in retards
    ])

    st.bar_chart(
        df_retards.set_index("Ligne"),
        y="Retard moyen (min)",
    )
else:
    st.info("Aucune donnée de retard disponible.")

st.divider()

# Nombre de services par ligne
st.subheader("Nombre de services par ligne")

if services_par_ligne:
    df_services = pd.DataFrame([
        {
            "Ligne": noms_lignes.get(r["num_ligne"], str(r["num_ligne"])),
            "Nombre de services": r["nombre_services"],
        }
        for r in services_par_ligne
    ])

    st.bar_chart(
        df_services.set_index("Ligne"),
        y="Nombre de services",
    )
else:
    st.info("Aucun service disponible.")

st.divider()

# État du parc de véhicules
st.subheader("État du parc de véhicules")

if vehicules:
    df_vehicules = pd.DataFrame([
        {
            "Immatriculation": v["immatriculation"],
            "Type": v["type_vehicule"],
            "Capacité": v["capacite"],
            "État": v["etat"],
        }
        for v in vehicules
    ])

    st.dataframe(
        df_vehicules,
        use_container_width=True,
        hide_index=True,
    )
else:
    st.info("Aucun véhicule disponible.")
