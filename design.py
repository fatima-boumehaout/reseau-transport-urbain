import streamlit as st

BLEU_MARINE = "#14233C"
BLEU = "#3B6FE0"
BLEU_CLAIR = "#C5D5F7"
GRIS = "#7A869A"
GRIS_FOND = "#F4F6F9"


def appliquer_design():
    st.markdown(f"""
    <style>
    [data-testid="stHeader"] {{ background: transparent; }}
    .stApp {{ background: #DDE3EE; }}

    /* Grand panneau blanc */
    .block-container {{
        background: #FFFFFF;
        border-radius: 26px;
        padding: 28px 30px;
        margin-top: 3.5rem;
        margin-bottom: 1.5rem;
        max-width: 1280px;
    }}

    h1, h2, h3, h4 {{ color: {BLEU_MARINE}; font-weight: 600; }}

    /* Menu */
    [data-testid="stSidebar"] {{ background: #FFFFFF; }}
    [data-testid="stSidebar"] a {{ border-radius: 30px; padding: 8px 16px; }}
    [data-testid="stSidebar"] a[aria-current="page"] {{ background: {BLEU}; }}
    [data-testid="stSidebar"] a[aria-current="page"] span {{ color: #FFFFFF; }}

    /* Cartes : tous les st.container dont la clé commence par carte_ */
    [class*="st-key-carte_"] {{
        background: {GRIS_FOND};
        border-radius: 20px;
        padding: 18px 20px;
    }}
    [data-testid="stMetric"] {{ background: {GRIS_FOND}; border-radius: 18px; padding: 16px; }}
    [class*="st-key-carte_"] [data-testid="stMetric"] {{ padding: 0; }}
    [data-testid="stForm"] {{ background: {GRIS_FOND}; border: none; border-radius: 20px; }}
    [data-testid="stButton"] button, [data-testid="stFormSubmitButton"] button {{ border-radius: 30px; }}

    .hero {{ margin-bottom: 18px; }}
    .hero h1 {{ margin: 0; padding: 0; font-size: 1.6rem; }}
    .hero p, .feature-card p, .section-label {{ color: {GRIS}; margin: 4px 0 0; }}
    .hero-label, .feature-icon {{ display: none; }}
    .feature-card {{ background: {GRIS_FOND}; border-radius: 20px; padding: 18px; min-height: 120px; }}
    .feature-card h3 {{ font-size: 1rem; margin: 0; }}
    </style>
    """, unsafe_allow_html=True)


def entete(titre, sous_titre):
    st.markdown(
        f'<div class="hero"><h1>{titre}</h1><p>{sous_titre}</p></div>',
        unsafe_allow_html=True
    )


def afficher_graphe(fig, hauteur):
    """Même apparence pour tous les graphiques."""
    fig.update_layout(
        height=hauteur,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color=BLEU_MARINE,
        margin=dict(l=0, r=0, t=0, b=0),
        hoverlabel=dict(bgcolor=BLEU_MARINE, font_color="#FFFFFF"),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
