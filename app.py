import streamlit as st  # <-- Vérifie bien qu'il y a "as st" ici !
from streamlit_option_menu import option_menu

# Cette ligne DOIT être la première commande Streamlit du fichier
st.set_page_config(page_title="Mon Portfolio Data Analyst", page_icon="📊", layout="wide")

# --- STYLE CSS PERSONNALISÉ ---
st.markdown("""
    <style>
    .main-title { font-size: 40px; font-weight: bold; color: #1E3A8A; }
    .subtitle { font-size: 20px; color: #4B5563; margin-bottom: 20px; }
    .highlight { color: #3B82F6; font-weight: bold; }
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# ... (et tu colles la suite du code de la barre de navigation et des sections)