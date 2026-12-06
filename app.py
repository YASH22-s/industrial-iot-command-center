import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import time

st.set_page_config(
    page_title="Industrial Command Center",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM STYLING ----------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1017;
    color: #e6edf5;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding: 2rem 2.5rem;
    max-width: 1600px;
}

section[data-testid="stSidebar"] {
    background: #101923;
    border-right: 1px solid #202e3b;
}

section[data-testid="stSidebar"] * {
    color: #d9e4ee;
}

.main-title {
    font-size: 30px;
    font-weight: 800;
    color: #f2f7fc;
    letter-spacing: -1px;
}

.subtitle {
    color: #8293a5;
    font-size: 13px;
    margin-top: 5px;
}

.status-pill {
    background: #12352e;
    color: #42e3ae;
    border: 1px solid #1d6653;
    padding: 8px 14px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}

.metric-card {
    background: linear-gradient(145deg, #17232f, #111a24);
    border: 1px solid #263746;
    border-radius: 14px;
    padding: 20px;
    min-height: 135px;
}

.metric-label {
    color: #91a4b6;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-value {
    font-size: 32px;
    font-weight: 800;
    color: #f3f7fb;
    margin-top: 12px;
}

.metric-note {
    color: #35d9aa;
    font-size: 12px;
    margin-top: 8px;
}

.section-heading {
    color: #eaf2f9;
    font-size: 17px;
    font-weight: 700;
    margin: 12px 0 15px 0;
}

.panel {
    background: #121d28;
    border: 1px solid #263746;
    border-radius: 14px;
    padding: 20px;
}

div[data-testid="stButton"] button {
    background: #16b8a0;
    color: #061411;
    border: none;
    border-radius: 8px;
    font-weight: 700;
}

div[data-testid="stButton"] button:hover {
    background: #36e0c3;
    color: #061411;
}

div[data-testid="stDownloadButton"] button {
    background: #172b3a;
    border: 1px solid #2c5269;
    color: #c8e8f5;
    border-radius: 8px;
}

div[data-testid="stTabs"] button {
    color: #9fb2c3;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------- SESSION DATA ----------

if "history" not in st.session_state:
    st.session_state.history = []

if "alerts" not in st.session_state:
    st.session_state.alerts = []

if "machine_running" not in st.session_state:
    st.session_state.machine_running = True


# ---------- SIDEBAR ----------

with st.sidebar:
    st.markdown("## ⚙️ INDUSTRIAL")
    st.caption("COMMAND CENTER · V2.0")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Overview", "Sensor Analytics", "Alert Center", "Data Export"]
    )

    st.divider()
    st.markdown("### SYSTEM CONTROL")

    machine_running = st.toggle(
        "Machine Power",
        value=st.session_state.machine_running
    )
    st.session_state.machine_running = machine_running

    refresh_rate = st.selectbox(
        "Refresh interval",
        [5, 10, 15, 30],
        index=1
    )

    st.divider()
    st.caption("INDUSTRIAL IoT PLATFORM")
    st.caption("Simulation Mode · v2.0")


# ---------- SENSOR SIMULATION ----------

if machine_running:
    temperature = round(np.random.uniform(28, 68), 1)
    humidity = round(np.random.uniform(35, 85), 1)
    gas_index = round(np.random.uniform(100, 900), 0)
    vibration = round(np.random.uniform(1, 12), 2)
else:
    temperature = 0
    humidity = 0
    gas_index = 0
    vibration = 0

now = datetime.now()

if machine_running:
    sensor_record = {
        "Time": now,
        "Temperature": temperature,
        "Humidity": humidity,
        "Gas Index": gas_index,
        "Vibration": vibration
    }

    st.session_state.history.append(sensor_record)
    st.session_state.history = st.session_state.history[-100:]

    if temperature > 55:
        st.session_state.alerts.append({
            "Time": now.strftime("%H:%M:%S"),
            "Sensor": "Temperature",
            "Reading": f"{temperature} °C",
            "Severity": "WARNING"
        })

    if vibration > 10:
        st.session_state.alerts.append({
            "Time": now.strftime("%H:%M:%S"),
            "Sensor": "Vibration",
            "Reading": f"{vibration} mm/s (simulated)",
            "Severity": "CRITICAL"
        })

    st.session_state.alerts = st.session_state.alerts[-50:]

history_df = pd.DataFrame(st.session_state.history)


# ---------- HEADER ----------

left, right = st.columns([4, 1])

with left:
    st.markdown(
        '<div class="main-title">Industrial Command Center</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">Industrial monitoring and machine analytics dashboard</div>',
        unsafe_allow_html=True
    )

with right:
    if machine_running:
        st.markdown(
            '<div class="status-pill">● SYSTEM ONLINE</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<div class="status-pill" style="background:#39251d;color:#ffad75;">● MACHINE OFFLINE</div>',
            unsafe_allow_html=True
        )

st.write("")


# ---------- OVERVIEW ----------

if page == "Overview":
    st.markdown(
        '<div class="section-heading">LIVE SENSOR OVERVIEW</div>',
        unsafe_allow_html=True
    )

    columns = st.columns(4)
    metrics = [
        ("TEMPERATURE", f"{temperature} °C", "Thermal sensor"),
        ("HUMIDITY", f"{humidity} %", "Environment sensor"),
        ("GAS INDEX", f"{gas_index}", "Simulated raw index"),
        ("VIBRATION", f"{vibration}", "Simulated mm/s")
    ]

    for column, (label, value, note) in zip(columns, metrics):
        with column:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.markdown(
        '<div class="section-heading">SENSOR PERFORMANCE</div>',
        unsafe_allow_html=True
    )

    if len(history_df) > 1:
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=history_df["Time"],
            y=history_df["Temperature"],
            name="Temperature",
            line=dict(color="#26d9c2", width=3),
            fill="tozeroy",
            fillcolor="rgba(38,217,194,0.07)"
        ))

        fig.add_trace(go.Scatter(
            x=history_df["Time"],
            y=history_df["Humidity"],
            name="Humidity",
            line=dict(color="#5a9cff", width=2)
        ))

        fig.update_layout(
            paper_bgcolor="#121d28",
            plot_bgcolor="#121d28",
            font=dict(color="#a9bac9"),
            height=350,
            margin=dict(l=15, r=15, t=25, b=15),
            legend=dict(orientation="h", y=1.12),
            xaxis=dict(showgrid=False),
            yaxis=dict(gridcolor="#263746"),
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Collecting sensor data. Chart history will build after a few refreshes.")

    st.markdown(
        '<div class="section-heading">MACHINE INFORMATION</div>',
        unsafe_allow_html=True
    )

    machine_col1, machine_col2, machine_col3 = st.columns(3)
    machine_col1.markdown(
        '<div class="panel"><b>Machine ID</b><br><br>IND-MC-001</div>',
        unsafe_allow_html=True
    )
    machine_col2.markdown(
        '<div class="panel"><b>Operating Mode</b><br><br>Simulation</div>',
        unsafe_allow_html=True
    )
    machine_col3.markdown(
        '<div class="panel"><b>Last Update</b><br><br>' + now.strftime("%H:%M:%S") + '</div>',
        unsafe_allow_html=True
    )


# ---------- SENSOR ANALYTICS ----------

elif page == "Sensor Analytics":
    st.markdown(
        '<div class="section-heading">SENSOR ANALYTICS</div>',
        unsafe_allow_html=True
    )

    if not history_df.empty:
        selected_sensor = st.selectbox(
            "Select sensor",
            ["Temperature", "Humidity", "Gas Index", "Vibration"]
        )

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=history_df["Time"],
            y=history_df[selected_sensor],
            mode="lines+markers",
            line=dict(color="#20d7bf", width=3),
            marker=dict(size=5)
        ))

        fig.update_layout(
            title=f"{selected_sensor} History",
            paper_bgcolor="#121d28",
            plot_bgcolor="#121d28",
            font=dict(color="#c5d4e1"),
            height=450,
            xaxis=dict(showgrid=False),
            yaxis=dict(gridcolor="#263746")
        )

        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(history_df, use_container_width=True)
    else:
        st.info("No sensor history available yet. Turn on the machine to start collecting data.")


# ---------- ALERT CENTER ----------

elif page == "Alert Center":
    st.markdown(
        '<div class="section-heading">ALERT CENTER</div>',
        unsafe_allow_html=True
    )

    if st.session_state.alerts:
        alert_df = pd.DataFrame(st.session_state.alerts)
        st.dataframe(alert_df, use_container_width=True)
    else:
        st.success("No alerts recorded. No simulated threshold events at this time.")

    if st.button("Clear Alert History"):
        st.session_state.alerts = []
        st.rerun()


# ---------- DATA EXPORT ----------

elif page == "Data Export":
    st.markdown(
        '<div class="section-heading">DATA MANAGEMENT</div>',
        unsafe_allow_html=True
    )

    if not history_df.empty:
        st.dataframe(history_df, use_container_width=True)

        csv_file = history_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download Sensor Report",
            data=csv_file,
            file_name="industrial_sensor_report.csv",
            mime="text/csv"
        )
    else:
        st.info("No data available for export yet.")


# ---------- FOOTER AND REFRESH ----------

st.divider()
st.caption(
    "INDUSTRIAL IoT COMMAND CENTER · V2.0 · "
    "Simulation only · " + now.strftime("%d %b %Y %H:%M:%S")
)

time.sleep(refresh_rate)
st.rerun()
