import streamlit as st

from design import appliquer_design

st.set_page_config(
    page_title="Réseau de transport urbain",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

appliquer_design()

with st.sidebar:
    st.markdown("""
    <div style="padding: 15px 5px 25px 5px;">
        <div style="font-size: 2.2rem;">🚌</div>
        <div style="font-size: 1.15rem; font-weight: 800; color: white;">
            URBAN MOBILITY
        </div>
        <div style="font-size: 0.75rem; color: #BDE2F7;">
            RABAT · SALÉ · TÉMARA
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="hero-label">Plateforme de gestion et de supervision</div>
    <h1>Réseau de transport urbain</h1>
    <p>
        Une plateforme dédiée à la gestion, au suivi et à l'analyse
        du réseau de transport de Rabat–Salé–Témara.
        Retrouvez les informations essentielles et gérez les
        différentes composantes du réseau depuis un seul espace.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-label">ESPACE DE TRAVAIL</div>', unsafe_allow_html=True)
st.header("Explorez votre réseau")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📍</div>
        <h3>Stations et quartiers</h3>
        <p>Consultez les stations, leurs coordonnées géographiques
        et leur répartition dans les quartiers.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚌</div>
        <h3>Parc de véhicules</h3>
        <p>Gérez les véhicules, leurs caractéristiques et
        leur état de fonctionnement.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🗓️</div>
        <h3>Services et planification</h3>
        <p>Consultez les services de transport et les
        fonctionnalités de planification.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <h3>Statistiques</h3>
        <p>Analysez les indicateurs et les données
        du réseau de transport.</p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🗺️</div>
        <h3>Cartographie</h3>
        <p>Explorez la répartition géographique des
        stations et des lignes.</p>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⚙️</div>
        <h3>Administration</h3>
        <p>Accédez aux outils de gestion et de suivi
        des données du réseau.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.caption("Plateforme de gestion du réseau de transport urbain · Rabat–Salé–Témara")