"""Dashboard Streamlit para visualização do monitor de concorrentes."""
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Monitor de Concorrentes", layout="wide")
st.title("🔍 Monitor de Concorrentes")

col1, col2, col3 = st.columns(3)
col1.metric("Concorrentes Monitorados", "3", "")
col2.metric("Produtos Rastreados", "150", "+12")
col3.metric("Alertas Hoje", "5", "🔴 +3")

df = pd.DataFrame({
    "Concorrente": ["Empresa A", "Empresa B", "Empresa C"] * 5,
    "Produto": [f"Produto {i}" for i in range(15)],
    "Preço Deles": [100 + i*10 for i in range(15)],
    "Nosso Preço": [105 + i*10 for i in range(15)],
})

st.subheader("📊 Comparativo de Preços")
fig = px.bar(df, x="Produto", y=["Preço Deles", "Nosso Preço"], barmode="group")
st.plotly_chart(fig, use_container_width=True)
