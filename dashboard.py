import streamlit as st
import json
import os
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

DB_FILE = "thermobin_final_data.json"
LOCATIONS = ["Naga City People's Market Bin", "Plaza Rizal Bin", "ADNU Bin"]

def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f: return json.load(f)
    return {loc: {"temp": 30, "moist": 50, "n": 10, "p": 10, "k": 10, "status": "Available/Empty"} for loc in LOCATIONS}

def save_data(data):
    with open(DB_FILE, "w") as f: json.dump(data, f)

def get_recommendation(n, p, k):
    if n >= 15: return "Leafy Crops", "Seedling/Vegetative"
    if p >= 20: return "Fruiting", "Pre-bloom/Flowering"
    if k >= 20: return "Root Crops", "Fruiting/Root"
    return "All-Purpose Use", "Seedling/Vegetative"

st.set_page_config(page_title="Thermobin Monitor", layout="wide")
st_autorefresh(interval=5000, key="datarefresh")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@800;900&family=Dancing+Script:wght@600&display=swap');
    .stApp { background-color: #FFFFFF; }
    .hero-title { font-family: 'Inter', sans-serif; font-weight: 800; color: #2E7D32; font-size: 55px !important; margin-top: -65px; }
    .sub-title { font-family: 'Inter', sans-serif; color: #666666; font-size: 20px; }
    [data-testid="stSidebar"] { background-color: #2E7D32 !important; }
    .status-card { background: #fdfdfd; padding: 25px; border-radius: 15px; border: 1px solid #eeeeee; text-align: center; }
    .big-status { font-size: 55px; font-weight: 800; color: #1B5E20; }
    .metric-val { font-size: 40px; font-weight: 700; }
    .rec-box { background-color: #1B5E20; padding: 20px; border-radius: 12px; color: white; }
    .motto { font-family: 'Dancing Script', cursive; font-size: 32px; color: #2E7D32; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

data = load_data()

with st.sidebar:
    st.markdown("<h1 style='color:white; text-align:center;'>THERMOBIN</h1>", unsafe_allow_html=True)
    user_location = st.radio("Sites", LOCATIONS)
    
    with st.expander("🛠 REMOTE CONTROL"):
        admin_target = st.selectbox("Site to Edit", LOCATIONS)
        a_temp = st.slider("Temp", 0, 100, data[admin_target]["temp"])
        a_moist = st.slider("Moisture", 0, 100, data[admin_target]["moist"])
        a_stat = st.selectbox("Phase", ["Available/Empty", "Running", "Ready for Collection"])
        if st.button("SAVE UPDATES"):
            data[admin_target].update({"temp": a_temp, "moist": a_moist, "status": a_stat})
            save_data(data)
            st.rerun()

bin_info = data[user_location]
st.markdown('<p class="hero-title">THERMOBIN</p>', unsafe_allow_html=True)
st.markdown(f'<p class="sub-title">Monitoring Station: {user_location}</p>', unsafe_allow_html=True)

# Main Status
st.markdown(f'<div class="status-card"><div class="big-status">{bin_info["status"]}</div></div>', unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown(f'<div class="status-card"><p>TEMP</p><div class="metric-val" style="color:#D32F2F;">{bin_info["temp"]}°C</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="status-card"><p>MOISTURE</p><div class="metric-val" style="color:#1976D2;">{bin_info["moist"]}%</div></div>', unsafe_allow_html=True)

# Plotly NPK
fig = go.Figure(go.Bar(
    x=[bin_info['k'], bin_info['p'], bin_info['n']],
    y=['Potassium (K)', 'Phosphorus (P)', 'Nitrogen (N)'],
    orientation='h',
    marker=dict(color=['#A5D6A7', '#4CAF50', '#1B5E20'])
))
st.plotly_chart(fig, use_container_width=True)

p_type, p_stage = get_recommendation(bin_info['n'], bin_info['p'], bin_info['k'])
st.markdown(f'<div class="rec-box">🌱 Recommended: {p_type} ({p_stage} stage)</div>', unsafe_allow_html=True)