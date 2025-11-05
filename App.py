# xui-sports-dashboard-v2
Sports betting tracker whit EV, Dark Mode
import streamlit as st
import pandas as pd

# Config
st.set_page_config(page_title="Xui Sports Dashboard", layout="wide")

st.markdown("""
<style>
body {background-color: #0d1117;}
[data-testid="stAppViewContainer"] {background-color: #0d1117;}
[data-testid="stSidebar"] {background-color: #161b22;}
h1, h2, h3, h4, h5, h6, p, label, span, div {color: #fff !important;}
</style>
""", unsafe_allow_html=True)

st.title("📊 Xui Sports Dashboard")
st.write("Modo: **Mixto — Manual + Automatizable**")

# If no data yet
if "bets" not in st.session_state:
    st.session_state.bets = pd.DataFrame(columns=[
        "Fecha", "Deporte", "Liga", "Pick", "Cuota", "Stake", "Resultado", "Ganancia"
    ])

# Form to add bets
with st.expander("➕ Agregar apuesta"):
    with st.form("agregar"):
        fecha = st.date_input("Fecha")
        deporte = st.selectbox("Deporte", ["Fútbol", "NBA", "Tenis", "Otros"])
        liga = st.text_input("Liga / Competición")
        pick = st.text_input("Pick / Selección")
        cuota = st.number_input("Cuota", step=0.01)
        stake = st.number_input("Stake (unidad)", step=1)
        resultado = st.selectbox("Resultado", ["Pendiente", "Ganada", "Perdida"])
        
        enviado = st.form_submit_button("Guardar ✅")

    if enviado:
        ganancia = 0
        if resultado == "Ganada":
            ganancia = (cuota * stake) - stake
        elif resultado == "Perdida":
            ganancia = -stake

        st.session_state.bets.loc[len(st.session_state.bets)] = [
            fecha, deporte, liga, pick, cuota, stake, resultado, ganancia
        ]
        st.success("Apuesta guardada ✅")

# Stats
st.header("📈 Estadísticas")

df = st.session_state.bets
if len(df) > 0:
    total = df["Ganancia"].sum()
    ganadas = len(df[df["Resultado"] == "Ganada"])
    perdidas = len(df[df["Resultado"] == "Perdida"])
    winrate = (ganadas / (ganadas + perdidas) * 100) if (ganadas+perdidas)>0 else 0
    roi = (total / df["Stake"].sum()) * 100 if df["Stake"].sum() > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Ganancia total", f"{total:.2f} u")
    col2.metric("Winrate", f"{winrate:.1f}%")
    col3.metric("ROI", f"{roi:.1f}%")
    col4.metric("Apuestas registradas", len(df))

st.header("📚 Historial")
st.dataframe(df, use_container_width=True)
