
import sqlite3
import streamlit as st

from fonctions import (
    lister_vehicules,
    ajouter_vehicule,
    modifier_vehicule,
    modifier_etat_vehicule,
    supprimer_vehicule,
)

st.title("Gestion des véhicules")

vehicules = lister_vehicules()

st.metric("Nombre total de véhicules", len(vehicules))

st.subheader("Liste des véhicules")

recherche = st.text_input("Rechercher par immatriculation")

vehicules_filtres = [
    v for v in vehicules
    if recherche.lower() in v["immatriculation"].lower()
]

if vehicules_filtres:
    st.dataframe(
        [
            {
                "Immatriculation": v["immatriculation"],
                "Type": v["type_vehicule"],
                "Capacité": v["capacite"],
                "Date de mise en service": v["date_mise_service"],
                "État": v["etat"],
            }
            for v in vehicules_filtres
        ],
        use_container_width=True,
        hide_index=True,
    )
else:
    st.info("Aucun véhicule trouvé.")

st.divider()

action = st.radio(
    "Choisir une opération",
    ["Ajouter", "Modifier", "Changer l'état", "Supprimer"],
    horizontal=True,
)

par_immatriculation = {
    v["immatriculation"]: v for v in vehicules
}

if action == "Ajouter":

    st.subheader("Ajouter un véhicule")

    with st.form("ajouter_vehicule"):
        immatriculation = st.text_input("Immatriculation")
        type_vehicule = st.selectbox(
            "Type",
            ["bus", "tramway"]
        )
        capacite = st.number_input(
            "Capacité",
            min_value=1,
            value=50
        )
        date_mise_service = st.date_input(
            "Date de mise en service"
        )
        etat = st.selectbox(
            "État",
            ["en service", "en maintenance", "hors service"]
        )

        valider = st.form_submit_button("Ajouter")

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
                    etat,
                )
            except sqlite3.IntegrityError:
                st.error("Cette immatriculation existe déjà ou les données sont invalides.")
            else:
                st.success("Véhicule ajouté avec succès.")
                st.rerun()

elif action == "Modifier":

    st.subheader("Modifier un véhicule")

    if not vehicules:
        st.info("Aucun véhicule disponible.")
        st.stop()

    immatriculation = st.selectbox(
        "Choisir un véhicule",
        list(par_immatriculation),
    )

    v = par_immatriculation[immatriculation]

    with st.form("modifier_vehicule"):
        type_vehicule = st.selectbox(
            "Type",
            ["bus", "tramway"],
            index=["bus", "tramway"].index(v["type_vehicule"]),
        )
        capacite = st.number_input(
            "Capacité",
            min_value=1,
            value=int(v["capacite"]),
        )
        date_mise_service = st.date_input(
            "Date de mise en service",
            value=__import__("datetime").date.fromisoformat(v["date_mise_service"]),
        )
        etat = st.selectbox(
            "État",
            ["en service", "en maintenance", "hors service"],
            index=["en service", "en maintenance", "hors service"].index(v["etat"]),
        )

        valider = st.form_submit_button("Enregistrer les modifications")

    if valider:
        try:
            modifier_vehicule(
                immatriculation,
                type_vehicule,
                capacite,
                date_mise_service.isoformat(),
                etat,
            )
        except sqlite3.IntegrityError:
            st.error("Impossible de modifier ce véhicule.")
        else:
            st.success("Véhicule modifié avec succès.")
            st.rerun()

elif action == "Changer l'état":

    st.subheader("Modifier l'état d'un véhicule")

    if not vehicules:
        st.info("Aucun véhicule disponible.")
        st.stop()

    immatriculation = st.selectbox(
        "Choisir un véhicule",
        list(par_immatriculation),
    )

    nouvel_etat = st.selectbox(
        "Nouvel état",
        ["en service", "en maintenance", "hors service"],
    )

    if st.button("Enregistrer l'état"):
        try:
            modifier_etat_vehicule(immatriculation, nouvel_etat)
        except sqlite3.IntegrityError:
            st.error("Impossible de modifier l'état.")
        else:
            st.success("État modifié avec succès.")
            st.rerun()

elif action == "Supprimer":

    st.subheader("Supprimer un véhicule")

    if not vehicules:
        st.info("Aucun véhicule disponible.")
        st.stop()

    immatriculation = st.selectbox(
        "Choisir un véhicule",
        list(par_immatriculation),
    )

    confirmation = st.checkbox("Je confirme la suppression de ce véhicule")

    if st.button("Supprimer", disabled=not confirmation):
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
