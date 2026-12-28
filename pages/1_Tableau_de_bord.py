import pandas as pd
import plotly.express as px
import streamlit as st

from design import appliquer_design, entete, afficher_graphe, BLEU_MARINE, BLEU, BLEU_CLAIR
from fonctions import (
    lister_stations,
    lister_vehicules,
    lister_lignes,
    total_passagers,
    total_passagers_reduction,
    pourcentage_stations_pmr,
    frequentation_par_ligne,
    retard_moyen_par_ligne,
    nombre_services_par_ligne,
)

st.set_page_config(page_title="Tableau de bord | Réseau urbain", layout="wide")
appliquer_design()

stations = lister_stations()
vehicules = lister_vehicules()
lignes = lister_lignes()

noms_lignes = {ligne["num_ligne"]: ligne["nom_ligne"] for ligne in lignes}

# Une valeur par ligne du réseau
passagers = {r["num_ligne"]: r["total_passagers"] or 0 for r in frequentation_par_ligne()}
retards = {r["num_ligne"]: r["retard_moyen"] or 0 for r in retard_moyen_par_ligne()}
services = {r["num_ligne"]: r["nombre_services"] or 0 for r in nombre_services_par_ligne()}

retard_global = sum(retards.values()) / len(retards) if retards else 0


def nombre(valeur):
    return f"{valeur:,}".replace(",", " ")


def mini_graphe(valeurs):
    """Petites barres : les 7 lignes avec les plus grandes valeurs."""
    plus_grandes = sorted(valeurs.items(), key=lambda v: v[1])[-7:]
    if not plus_grandes:
        return

    fig = px.bar(
        x=[noms_lignes.get(num, str(num)) for num, _ in plus_grandes],
        y=[valeur for _, valeur in plus_grandes],
    )
    fig.update_traces(
        marker_color=[BLEU_CLAIR] * (len(plus_grandes) - 1) + [BLEU],
        marker_cornerradius=6,
        hovertemplate="<b>%{x}</b> : %{y:.4~g}<extra></extra>",
    )
    fig.update_xaxes(visible=False, type="category")
    fig.update_yaxes(visible=False)
    afficher_graphe(fig, 75)


def carte_chiffre(cle, titre, valeur, donnees):
    with st.container(key=cle):
        gauche, droite = st.columns([1.2, 1], vertical_alignment="bottom")
        gauche.metric(titre, valeur)
        with droite:
            mini_graphe(donnees)


entete("Tableau de bord", "Réseau de transport de Rabat–Salé–Témara")

# Ligne 1 : trois chiffres avec mini-graphiques
c1, c2, c3 = st.columns(3)
with c1:
    carte_chiffre("carte_passagers", "Passagers", nombre(total_passagers() or 0), passagers)
with c2:
    carte_chiffre("carte_retard", "Retard moyen", f"{retard_global:.1f} min", retards)
with c3:
    carte_chiffre("carte_services", "Services", nombre(sum(services.values())), services)

# Ligne 2 : détail d'une ligne, véhicules, carte
col_ligne, col_parc, col_carte = st.columns([1, 1, 1.4])

with col_ligne:
    with st.container(key="carte_ligne", height=430, border=False):
        st.markdown("#### Détail d'une ligne")

        if noms_lignes:
            num = st.selectbox(
                "Ligne", list(noms_lignes),
                format_func=lambda n: noms_lignes[n],
                label_visibility="collapsed",
            )
            st.metric("Passagers", nombre(passagers.get(num, 0)))
            st.metric("Retard moyen", f"{retards.get(num, 0):.1f} min")
            st.metric("Services", services.get(num, 0))
        else:
            st.info("Aucune ligne disponible.")

with col_parc:
    with st.container(key="carte_parc", height=430, border=False):
        st.markdown("#### Véhicules")

        if vehicules:
            etats = pd.Series([v["etat"] for v in vehicules]).value_counts().reset_index()
            etats.columns = ["État", "Nombre"]
            actifs = sum(v["etat"] == "en service" for v in vehicules)

            fig = px.pie(
                etats, names="État", values="Nombre", hole=0.75, color="État",
                color_discrete_map={
                    "en service": BLEU,
                    "en maintenance": BLEU_MARINE,
                    "hors service": "#B8C1D1",
                },
            )
            fig.update_traces(textinfo="none", marker_line=dict(color="#F4F6F9", width=4))
            fig.update_layout(
                legend=dict(orientation="h", y=-0.05),
                annotations=[dict(
                    text=f"<b>{actifs}</b> / {len(vehicules)}<br>en service",
                    showarrow=False, font_size=18,
                )],
            )
            afficher_graphe(fig, 300)
        else:
            st.info("Aucun véhicule disponible.")

with col_carte:
    with st.container(key="carte_reseau", height=430, border=False):
        st.markdown("#### Carte des stations")

        if stations:
            df = pd.DataFrame([
                {
                    "Station": s["nom_station"],
                    "lat": s["latitude"],
                    "lon": s["longitude"],
                }
                for s in stations
            ]).dropna()

            fig = px.scatter_map(
                df, lat="lat", lon="lon", hover_name="Station",
                hover_data={"lat": False, "lon": False},
                zoom=10, map_style="carto-positron",
                color_discrete_sequence=[BLEU],
            )
            afficher_graphe(fig, 330)
        else:
            st.info("Aucune station disponible.")

# Ligne 3 : classement des lignes et chiffres du réseau
col_classement, col_reseau = st.columns([2.4, 1])

with col_classement:
    with st.container(key="carte_classement"):
        st.markdown("#### Les 10 lignes les plus fréquentées")

        if passagers:
            df = pd.DataFrame([
                {"Ligne": noms_lignes.get(n, str(n)), "Passagers": p}
                for n, p in passagers.items()
            ]).nlargest(10, "Passagers")

            fig = px.bar(df, x="Ligne", y="Passagers", text="Passagers")
            fig.update_traces(marker_color=BLEU, marker_cornerradius=8, textposition="outside",
                              cliponaxis=False)
            fig.update_xaxes(type="category", title="")
            fig.update_yaxes(visible=False, range=[0, df["Passagers"].max() * 1.15 or 1])
            afficher_graphe(fig, 260)
        else:
            st.info("Aucune donnée de fréquentation disponible.")

with col_reseau:
    with st.container(key="carte_chiffres"):
        st.markdown("#### Réseau")
        a, b = st.columns(2)
        a.metric("Stations", nombre(len(stations)))
        b.metric("Lignes", len(lignes))
        a.metric("Accès PMR", f"{pourcentage_stations_pmr() or 0:.0f} %")
        b.metric("Réductions", nombre(total_passagers_reduction() or 0))

st.caption(
    "Stations et lignes issues de l'importation des fichiers réels. "
    "Accessibilité PMR et données d'exploitation simulées."
)
