import streamlit as st
import pandas as pd
import traitements
from design import appliquer_design

appliquer_design()
st.title("Statistiques")

st.metric("Retard moyen global (min)", round(traitements.retard_moyen_global(), 1))

st.subheader("Fréquentation par ligne")
freq = pd.DataFrame(traitements.stats_frequentation(), columns=["Ligne", "Passagers"])
st.dataframe(freq, hide_index=True)
st.bar_chart(freq, x="Ligne", y="Passagers", sort=False)

st.subheader("Retard moyen par ligne")
retards = pd.DataFrame(traitements.stats_retards().items(), columns=["Ligne", "Retard (min)"])
st.dataframe(retards, hide_index=True)
st.bar_chart(retards, x="Ligne", y="Retard (min)")