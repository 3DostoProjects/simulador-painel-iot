# Simulador do painel IoT
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

# DostoLab Dashboard (modo design, com dados simulados)

import streamlit as st
import time
import random
import plotly.graph_objects as go

# ------------------------------------------------------------------
# CONFIGURAÇÃO DA PÁGINA
# ------------------------------------------------------------------
st.set_page_config(
    page_title="DostoLab IoT Premium",
    page_icon="🛰️",
    layout="wide"
)

# ------------------------------------------------------------------
# DATA STORE (SIMULADO)
# ------------------------------------------------------------------
@st.cache_resource
def get_data_store():
    return {
        'potX': 0, 'potY': 0,
        'accX': 0.0, 'accY': 0.0, 'accZ': 0.0,
        'up': 0, 'down': 0, 'left': 0, 'right': 0,
        'fire': 0, 'joy': 0
    }

data_store = get_data_store()

# ------------------------------------------------------------------
# SIMULAÇÃO DE DADOS (APENAS PARA VISUALIZAÇÃO)
# ------------------------------------------------------------------
def mock_data(store):
    store['potX'] = random.randint(0, 4095)
    store['potY'] = random.randint(0, 4095)

    store['accX'] = random.uniform(-9.8, 9.8)
    store['accY'] = random.uniform(-9.8, 9.8)
    store['accZ'] = random.uniform(-9.8, 9.8)

    for k in ['up', 'down', 'left', 'right', 'fire', 'joy']:
        store[k] = random.choice([0, 1])

mock_data(data_store)

# ------------------------------------------------------------------
# GAUGE PLOTLY (JOYSTICK)
# ------------------------------------------------------------------
def create_gauge(value, title, max_val):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title, 'font': {'size': 24}},
        gauge={
            'axis': {'range': [None, max_val]},
            'bar': {'color': "#00ffcc"},
            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 2,
            'bordercolor': "gray"
        }
    ))
    fig.update_layout(
        height=250,
        margin=dict(l=10, r=10, t=40, b=10),
        paper_bgcolor="rgba(0,0,0,0)"
    )
    return fig

# ------------------------------------------------------------------
# PLANO INERCIAL 2D (ACELERÔMETRO)
# ------------------------------------------------------------------
def create_accelerometer_plane(x, y, limit=10):
    fig = go.Figure()

    # Cursor
    fig.add_trace(go.Scatter(
        x=[x],
        y=[y],
        mode="markers",
        marker=dict(size=18, color="#00ffcc"),
        name="Aceleração"
    ))

    fig.update_layout(
        height=350,
        xaxis=dict(
            range=[-limit, limit],
            zeroline=True,
            zerolinecolor="gray",
            showgrid=True,
            gridcolor="rgba(200,200,200,0.2)",
            title="Eixo X (m/s²)"
        ),
        yaxis=dict(
            range=[-limit, limit],
            zeroline=True,
            zerolinecolor="gray",
            showgrid=True,
            gridcolor="rgba(200,200,200,0.2)",
            title="Eixo Y (m/s²)"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=40, t=40, b=40),
        showlegend=False
    )

    fig.update_yaxes(scaleanchor="x", scaleratio=1)
    return fig

# ------------------------------------------------------------------
# RENDERIZAÇÃO DO DASHBOARD
# ------------------------------------------------------------------
st.title("🛰️ Centro de Comando DostoLab")
st.markdown("---")

# Linha 1 — Joysticks
col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(
        create_gauge(data_store['potX'], "Joystick X", 4095),
        width="stretch"
    )
with col2:
    st.plotly_chart(
        create_gauge(data_store['potY'], "Joystick Y", 4095),
        width="stretch"
    )

# Linha 2 — Acelerômetro (Texto)
st.subheader("📐 Telemetria Inercial (MPU6050)")
c1, c2, c3 = st.columns(3)
c1.metric("Eixo X (m/s²)", f"{data_store['accX']:.2f}")
c2.metric("Eixo Y (m/s²)", f"{data_store['accY']:.2f}")
c3.metric("Eixo Z (m/s²)", f"{data_store['accZ']:.2f}")

# Linha 2.1 — Acelerômetro (Visual Gráfico)
st.subheader("🕸️ Plano Inercial (Visualização Gráfica)")
st.plotly_chart(
    create_accelerometer_plane(
        data_store['accX'],
        data_store['accY']
    ),
    width="stretch"
)

# Linha 3 — Botões
st.subheader("🕹️ Status dos Controles")
cols = st.columns(6)

b_states = ['up', 'down', 'left', 'right', 'fire', 'joy']
b_icons = ['⬆️ Up', '⬇️ Down', '⬅️ Left', '➡️ Right', '🔥 Fire', '🔘 Joy']

for i, btn in enumerate(b_states):
    status = "🟢 ON" if data_store[btn] else "🔴 OFF"
    cols[i].markdown(
        f"**{b_icons[i]}**<br>{status}",
        unsafe_allow_html=True
    )

st.markdown("---")

# Linha 4 — Atuadores (VISUAL)
st.subheader("⚡ Atuadores (Comandos Remotos)")
ctrl1, ctrl2 = st.columns(2)

with ctrl1:
    st.toggle("💡 Acionar Flash LED (Pino 33)")

with ctrl2:
    st.toggle("🔊 Acionar Buzzer (Pino 19)")

# ------------------------------------------------------------------
# LOOP DE ATUALIZAÇÃO
# ------------------------------------------------------------------
time.sleep(0.3)
st.rerun()


# Para rodar, dentro da pasta: python3 -m streamlit run preview.py
