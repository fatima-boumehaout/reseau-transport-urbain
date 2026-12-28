import streamlit as st
import pydeck as pdk
import traitements
from design import appliquer_design

appliquer_design()
st.title("Carte du réseau")

ligne = st.sidebar.selectbox("Ligne", ["Toutes"] + traitements.lister_numeros_lignes())
quartier = st.sidebar.selectbox("Quartier", ["Tous"] + traitements.lister_quartiers())
non_pmr = st.sidebar.checkbox("Stations non PMR seulement")
nom = st.text_input("Rechercher une station (nom exact)")

points, trajets, trouvee = traitements.preparer_carte(ligne, quartier, non_pmr, nom)

latitude, longitude, zoom = 34.0, -6.83, 11
if trouvee:
    latitude, longitude, zoom = trouvee["latitude"], trouvee["longitude"], 15
elif nom:
    st.warning("Station introuvable")

couche_lignes = pdk.Layer("PathLayer", trajets, get_path="path",
                          get_color="couleur", width_min_pixels=2, pickable=True)
couche_stations = pdk.Layer("ScatterplotLayer", points,
                            get_position=["longitude", "latitude"],
                            get_fill_color="couleur", get_radius=40,
                            radius_min_pixels=3, pickable=True)

st.pydeck_chart(pdk.Deck(
    layers=[couche_lignes, couche_stations],
    initial_view_state=pdk.ViewState(latitude=latitude, longitude=longitude, zoom=zoom),
    tooltip={"text": "{info}"},
    map_style="road",
))

accessibles = 0
for p in points:
    accessibles = accessibles + p["pmr"]
pourcentage = round(accessibles * 100 / len(points)) if points else 0

col1, col2 = st.columns(2)
col1.metric("Stations affichées", len(points))
col2.metric("Accessibles PMR", f"{pourcentage} %")