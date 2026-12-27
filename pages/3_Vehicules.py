import sqlite3
from datetime import date

import pandas as pd
import streamlit as st
from design import appliquer_design, entete
from fonctions import (
    lister_vehicules,
    ajouter_vehicule,
    modifier_vehicule,
    modifier_etat_vehicule,
    supprimer_vehicule,
)

st.set_page_config(
    page_title="Véhicules | Réseau urbain",
    layout="wide"
)

appliquer_design()
entete("Véhicules", "Suivi et gestion du parc de véhicules")

vehicules = lister_vehicules()

total = len(vehicules)
en_service = sum(v["etat"] == "en service" for v in vehicules)
maintenance = sum(v["etat"] == "en maintenance" for v in vehicules)
hors_service = sum(v["etat"] == "hors service" for v in vehicules)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total véhicules", total)
col2.metric("En service", en_service)
col3.metric("En maintenance", maintenance)
col4.metric("Hors service", hors_service)

st.divider()

st.subheader("Liste des véhicules")

col_recherche, col_type, col_etat = st.columns([2, 1, 1])

with col_recherche:
    recherche = st.text_input(
        "Rechercher",
        placeholder="Immatriculation..."
    )

with col_type:
    filtre_type = st.selectbox(
        "Type de véhicule",
        ["Tous", "bus", "tramway"]
    )

with col_etat:
    filtre_etat = st.selectbox(
        "État",
        ["Tous", "en service", "en maintenance", "hors service"]
    )

vehicules_filtres = vehicules

if recherche:
    vehicules_filtres = [
        v for v in vehicules_filtres
        if recherche.lower() in v["immatriculation"].lower()
    ]

if filtre_type != "Tous":
    vehicules_filtres = [
        v for v in vehicules_filtres
        if v["type_vehicule"] == filtre_type
    ]

if filtre_etat != "Tous":
    vehicules_filtres = [
        v for v in vehicules_filtres
        if v["etat"] == filtre_etat
    ]

st.caption(f"{len(vehicules_filtres)} véhicule(s) trouvé(s)")

if vehicules_filtres:
    df_vehicules = pd.DataFrame([
        {
            "Immatriculation": v["immatriculation"],
            "Type": v["type_vehicule"].capitalize(),
            "Capacité": v["capacite"],
            "Date de mise en service": v["date_mise_service"],
            "État": v["etat"].capitalize(),
        }
        for v in vehicules_filtres
    ])

    st.dataframe(
        df_vehicules,
        use_container_width=True,
        hide_index=True,
        height=400
    )
else:
    st.info("Aucun véhicule ne correspond aux critères de recherche.")

st.divider()

st.subheader("Gestion du parc")

action = st.radio(
    "Choisir une opération",
    ["Ajouter", "Modifier", "Changer l'état", "Supprimer"],
    horizontal=True
)

par_immatriculation = {
    v["immatriculation"]: v
    for v in vehicules
}

if action == "Ajouter":
    st.markdown("#### Ajouter un véhicule")

    with st.form("ajouter_vehicule"):
        col1, col2 = st.columns(2)

        with col1:
            immatriculation = st.text_input("Immatriculation")
            type_vehicule = st.selectbox("Type", ["bus", "tramway"])
            capacite = st.number_input("Capacité", min_value=1, value=50)

        with col2:
            date_mise_service = st.date_input(
                "Date de mise en service",
                value=date.today(),
                max_value=date.today()
            )

            etat = st.selectbox(
                "État",
                ["en service", "en maintenance", "hors service"]
            )

        valider = st.form_submit_button(
            "Ajouter le véhicule",
            type="primary",
            use_container_width=True
        )

    if valider:
        if not immatriculation.strip():
            st.error("L'immatriculation est obligatoire.")
        else:
            try:
                ajouter_vehicule(
                    immatriculation.strip(),
                    type_vehicule,
                    capacite,
                    date_mise_service.isoformat(),
                    etat
                )
            except sqlite3.IntegrityError:
                st.error("Cette immatriculation existe déjà ou les données sont invalides.")
            else:
                st.success("Véhicule ajouté avec succès.")
                st.rerun()

elif action in ["Modifier", "Changer l'état", "Supprimer"]:
    if not vehicules:
        st.info("Aucun véhicule disponible.")
        st.stop()

    immatriculation = st.selectbox(
        "Sélectionner un véhicule",
        list(par_immatriculation),
        format_func=lambda i: (
            f"{i} — {par_immatriculation[i]['type_vehicule']} "
            f"({par_immatriculation[i]['etat']})"
        )
    )

    v = par_immatriculation[immatriculation]

    if action == "Modifier":
        st.markdown("#### Modifier les informations")

        types = ["bus", "tramway"]
        etats = ["en service", "en maintenance", "hors service"]

        with st.form("modifier_vehicule"):
            col1, col2 = st.columns(2)

            with col1:
                type_vehicule = st.selectbox(
                    "Type",
                    types,
                    index=types.index(v["type_vehicule"])
                )

                capacite = st.number_input(
                    "Capacité",
                    min_value=1,
                    value=int(v["capacite"])
                )

            with col2:
                date_mise_service = st.date_input(
                    "Date de mise en service",
                    value=date.fromisoformat(v["date_mise_service"]),
                    max_value=date.today()
                )

                etat = st.selectbox(
                    "État",
                    etats,
                    index=etats.index(v["etat"])
                )

            valider = st.form_submit_button(
                "Enregistrer les modifications",
                type="primary",
                use_container_width=True
            )

        if valider:
            try:
                modifier_vehicule(
                    immatriculation,
                    type_vehicule,
                    capacite,
                    date_mise_service.isoformat(),
                    etat
                )
            except sqlite3.IntegrityError:
                st.error("Impossible de modifier ce véhicule.")
            else:
                st.success("Véhicule modifié avec succès.")
                st.rerun()

    elif action == "Changer l'état":
        st.markdown("#### Modifier l'état du véhicule")

        nouvel_etat = st.selectbox(
            "Nouvel état",
            ["en service", "en maintenance", "hors service"],
            index=["en service", "en maintenance", "hors service"].index(v["etat"])
        )

        if st.button(
            "Enregistrer le nouvel état",
            type="primary",
            use_container_width=True
        ):
            try:
                modifier_etat_vehicule(
                    immatriculation,
                    nouvel_etat
                )
            except sqlite3.IntegrityError:
                st.error("Impossible de modifier l'état du véhicule.")
            else:
                st.success("État modifié avec succès.")
                st.rerun()

    elif action == "Supprimer":
        st.warning(
            f"Vous allez supprimer le véhicule {immatriculation}."
        )

        confirmation = st.checkbox(
            "Je confirme la suppression de ce véhicule."
        )

        if st.button(
            "Supprimer le véhicule",
            type="primary",
            disabled=not confirmation,
            use_container_width=True
        ):
            try:
                supprimer_vehicule(immatriculation)
            except sqlite3.IntegrityError:
                st.error(
                    "Ce véhicule est lié à des services ou des maintenances. "
                    "Il ne peut pas être supprimé."
                )
            else:
                st.success("Véhicule supprimé avec succès.")
                st.rerun()

st.divider()

st.caption(
    "Réseau de transport urbain de Rabat–Salé–Témara | "
    "Données du parc de véhicules de démonstration."
)
