
import streamlit as st
import plotly.graph_objects as go

st.title("Kosmos-Simulator: 3D Universum")

namen = [
    "Andromeda (M31)", "Dreieck (M33)", "Whirlpool (M51)",
    "Sombrero (M104)", "M87", "NGC 4889", "NGC 4874",
    "EGSY8p7", "GN-z11"
]
x_werte = [0.0, 0.46, -9.00, -28.69, -8.08, 216.05, 264.61, -9900.00, 11412.11]
y_werte = [0.0, 0.46, 24.72, -5.06, -45.84, -216.05, -152.77, 5715.77, 5321.56]
z_werte = [0.0, 0.38, -9.58, 10.60, -25.24, 111.16, 111.16, -6600.00, 4583.07]
farben = ["gold"] * 9

fig = go.Figure(data=[go.Scatter3d(
    x=x_werte, y=y_werte, z=z_werte,
    mode="markers+text",
    text=namen,
    marker=dict(size=8, color=farben)
)])

fig.update_layout(template="plotly_dark", height=650)
st.plotly_chart(fig, use_container_width=True)
