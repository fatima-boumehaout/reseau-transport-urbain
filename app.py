import streamlit as st

st.set_page_config(
    page_title="Réseau de transport urbain",
    page_icon="🚌",
    layout="wide"
)

st.title("Réseau de transport urbain")

st.markdown("""
Bienvenue dans l'application de gestion du réseau de transport urbain
de Rabat–Salé–Témara.

Cette application permet de gérer :

- Les stations et les quartiers
- Les véhicules
- Les services de transport
- La planification
- Les statistiques
- La carte du réseau
""")

st.info("Sélectionnez une page dans le menu latéral pour commencer.")