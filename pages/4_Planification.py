import streamlit as st
import traitements

st.title("Planification des services")

with st.form("planification"):
    date_s = st.date_input("Date")
    heure = st.time_input("Heure")
    ligne = st.selectbox("Ligne", traitements.lister_numeros_lignes())
    vehicule = st.selectbox("Véhicule", traitements.lister_immatriculations())
    conducteur = st.selectbox("Conducteur", traitements.lister_ids_conducteurs())
    valider = st.form_submit_button("Planifier")

if valider:
    erreurs = traitements.planifier_service(
        str(date_s), heure.strftime("%H:%M"), ligne, vehicule, conducteur
    )
    if erreurs:
        for e in erreurs:
            st.error(e)
    else:
        st.success("Service planifié")

st.subheader("Liste des services")
st.dataframe(traitements.lister_services())