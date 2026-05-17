# =========================================================
# 🔥 Heat Transfer Visualizer
# Mechanical Engineering Mini Project
# Built with Python & Streamlit
# =========================================================

# ---------------- IMPORT LIBRARIES ----------------
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Heat Transfer Visualizer 🔥",
    page_icon="🔥",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* Main App Background */
.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(to bottom, #1e293b, #0f172a);
}

/* Sidebar Text */
[data-testid="stSidebar"] * {
    color: white;
}

/* Main Title */
.main-title {
    text-align: center;
    font-size: 52px;
    font-weight: bold;
    color: #f97316;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 20px;
    color: #cbd5e1;
    margin-bottom: 25px;
}

/* Glass Card */
.card {
    background: rgba(255,255,255,0.08);
    padding: 25px;
    border-radius: 18px;
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.1);
    box-shadow: 0px 6px 20px rgba(0,0,0,0.3);
    margin-bottom: 20px;
}

/* Metric Cards */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.08);
    border-radius: 15px;
    padding: 15px;
    border: 1px solid rgba(255,255,255,0.1);
}

/* Buttons */
.stButton>button {
    width: 100%;
    background: linear-gradient(to right, #f97316, #ef4444);
    color: white;
    border-radius: 12px;
    height: 50px;
    font-size: 17px;
    font-weight: bold;
    border: none;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 40px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("🔥 Heat Transfer")

    st.markdown("---")

    page = st.radio(
        "📌 Navigation",
        [
            "🏠 Home",
            "🌡️ Conduction",
            "💨 Convection",
            "🏭 Heat Loss",
            "⚡ Thermal Resistance"
        ]
    )

    st.markdown("---")

    dark_mode = st.toggle("🌙 Dark Mode")

    st.markdown("---")

    st.success("Mechanical Engineering Tool")

# =========================================================
# DARK MODE TOGGLE
# =========================================================

if dark_mode:

    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(to right, #020617, #111827);
    }

    </style>
    """, unsafe_allow_html=True)

# =========================================================
# HOME PAGE
# =========================================================

if page == "🏠 Home":

    st.markdown(
        '<div class="main-title">🔥 Heat Transfer Visualizer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Interactive Thermal Engineering Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="card">
    <h2>🌡️ About This Project</h2>

    <p>
    This application helps Mechanical Engineering students visualize
    important heat transfer concepts including:
    </p>

    <ul>
        <li>Conduction</li>
        <li>Convection</li>
        <li>Heat Loss Estimation</li>
        <li>Thermal Resistance Networks</li>
    </ul>

    <p>
    Built using Python, Streamlit, Plotly, and engineering equations.
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.info("👈 Use the sidebar to explore different thermal simulations")

# =========================================================
# CONDUCTION PAGE
# =========================================================

elif page == "🌡️ Conduction":

    st.markdown(
        '<div class="main-title">🌡️ Conduction Heat Transfer</div>',
        unsafe_allow_html=True
    )

    st.latex(r"Q = \frac{kA(T_1 - T_2)}{L}")

    st.markdown("""
    <div class="card">
    Fourier’s Law calculates heat transfer through a material.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        k = st.number_input(
            "Thermal Conductivity (k)",
            value=50.0
        )

        A = st.number_input(
            "Area (A)",
            value=2.0
        )

        L = st.number_input(
            "Thickness / Length (L)",
            value=0.5
        )

    with col2:

        T1 = st.number_input(
            "Hot Temperature T₁ (°C)",
            value=100.0
        )

        T2 = st.number_input(
            "Cold Temperature T₂ (°C)",
            value=30.0
        )

    # Conduction Calculation
    Q = (k * A * (T1 - T2)) / L

    delta_T = T1 - T2

    # Results
    st.metric("🔥 Heat Transfer Rate (Q)", f"{Q:.2f} W")

    st.metric("🌡️ Temperature Difference", f"{delta_T:.2f} °C")

    if T1 > T2:
        st.success("➡️ Heat flows from Hot to Cold")
    else:
        st.warning("⬅️ Heat flows from Cold to Hot")

    # Temperature Gradient Visualization
    temps = np.linspace(T1, T2, 10)

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            y=temps,
            mode='lines+markers',
            line=dict(width=6)
        )
    )

    fig.update_layout(
        title="Temperature Gradient",
        xaxis_title="Distance",
        yaxis_title="Temperature",
        template="plotly_dark",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# CONVECTION PAGE
# =========================================================

elif page == "💨 Convection":

    st.markdown(
        '<div class="main-title">💨 Convection Heat Transfer</div>',
        unsafe_allow_html=True
    )

    st.latex(r"Q = hA(T_s - T_{\infty})")

    col1, col2 = st.columns(2)

    with col1:

        h = st.number_input(
            "Heat Transfer Coefficient (h)",
            value=15.0
        )

        A = st.number_input(
            "Surface Area (A)",
            value=1.5
        )

    with col2:

        Ts = st.number_input(
            "Surface Temperature (°C)",
            value=120.0
        )

        T_inf = st.number_input(
            "Ambient Temperature (°C)",
            value=25.0
        )

    # Convection Calculation
    Q = h * A * (Ts - T_inf)

    effectiveness = abs((Ts - T_inf) / Ts) * 100

    st.metric("🔥 Convective Heat Transfer", f"{Q:.2f} W")

    st.metric("📊 Cooling Effectiveness", f"{effectiveness:.2f}%")

    # Airflow Visualization
    airflow = np.random.normal(0, 1, 100)

    fig, ax = plt.subplots(figsize=(8, 3))

    ax.plot(airflow)

    ax.set_title("Airflow Simulation")

    st.pyplot(fig)

# =========================================================
# HEAT LOSS PAGE
# =========================================================

elif page == "🏭 Heat Loss":

    st.markdown(
        '<div class="main-title">🏭 Heat Loss Estimator</div>',
        unsafe_allow_html=True
    )

    material = st.selectbox(
        "Select Material",
        [
            "Steel",
            "Brick",
            "Glass",
            "Wood"
        ]
    )

    # Material Conductivities
    conductivity = {
        "Steel": 50,
        "Brick": 0.7,
        "Glass": 1.05,
        "Wood": 0.12
    }

    k = conductivity[material]

    col1, col2 = st.columns(2)

    with col1:

        area = st.slider(
            "Area (m²)",
            1,
            100,
            10
        )

        thickness = st.slider(
            "Insulation Thickness (m)",
            1,
            20,
            5
        )

    with col2:

        deltaT = st.slider(
            "Temperature Difference",
            1,
            200,
            50
        )

    # Heat Loss Calculation
    Q_loss = (k * area * deltaT) / thickness

    efficiency = max(0, 100 - (Q_loss / 10))

    st.metric("🔥 Estimated Heat Loss", f"{Q_loss:.2f} W")

    st.metric("⚡ Efficiency Rating", f"{efficiency:.2f}%")

    st.progress(int(efficiency))

    # Pie Chart
    labels = ["Useful Energy", "Heat Loss"]

    values = [efficiency, 100 - efficiency]

    fig = go.Figure(
        data=[
            go.Pie(
                labels=labels,
                values=values
            )
        ]
    )

    fig.update_layout(
        title="Energy Distribution",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# THERMAL RESISTANCE PAGE
# =========================================================

elif page == "⚡ Thermal Resistance":

    st.markdown(
        '<div class="main-title">⚡ Thermal Resistance Network</div>',
        unsafe_allow_html=True
    )

    st.latex(r"R_{thermal} = \frac{L}{kA}")

    col1, col2 = st.columns(2)

    with col1:

        L = st.number_input(
            "Material Thickness (L)",
            value=0.3
        )

        k = st.number_input(
            "Thermal Conductivity (k)",
            value=45.0
        )

    with col2:

        A = st.number_input(
            "Area (A)",
            value=2.0
        )

    # Resistance Calculation
    R = L / (k * A)

    st.metric("⚡ Thermal Resistance", f"{R:.5f} K/W")

    # Resistance Network Diagram
    x = [0, 1, 2, 3]
    y = [1, 1, 1, 1]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode='lines+markers+text',
            text=["Heat Source", "R₁", "R₂", "Sink"],
            textposition="top center",
            line=dict(width=6)
        )
    )

    fig.update_layout(
        title="Thermal Resistance Network",
        template="plotly_dark",
        showlegend=False,
        height=350
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
🔥 Developed with Python & Streamlit | Mechanical Engineering Project
</div>
""", unsafe_allow_html=True)
