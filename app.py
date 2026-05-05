import streamlit as st
import pandas as pd

# Chargement du dataset taxis
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/taxis.csv"
df = pd.read_csv(url)

# Titre principal
st.title("Bienvenue sur le site web de Harry")

# Récupération des arrondissements uniques (sans les valeurs nan)
arrondissements = df["pickup_borough"].dropna().unique()

# Menu déroulant
arrondissement = st.selectbox(
    "Indiquez votre arrondissement de récupération",
    arrondissements
)

# Affichage du choix
st.write("Tu as choisi:", arrondissement)

# Dictionnaire associant chaque arrondissement à une image emblématique
images = {
    "Manhattan": "images/manhattan.jpg",
    "Brooklyn": "images/brooklyn.jpg",
    "Queens": "images/queens.jpg",
    "Bronx": "images/bronx.jpg"
}

# Affichage de l'image correspondante
st.image(images[arrondissement])