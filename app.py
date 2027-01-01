import math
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

# Verhindert, dass sich benachbarte Namen überlappen
text_positionen = [
    "bottom left",   # Andromeda (M31) -> Name nach unten links
    "top right",     # Dreieck (M33) -> Name nach oben rechts
    "top center",    # Whirlpool (M51)
    "top center",    # Sombrero (M104)
    "top center",    # M87
    "top left",      # NGC 4889 -> Name nach oben links
    "bottom right",  # NGC 4874 -> Name nach unten rechts
    "top center",    # EGSY8p7
    "top center"     # GN-z11
]

def skaliere(werte):
    return [math.copysign(math.log10(1 + abs(w)), w) for w in werte]

fig = go.Figure(data=[go.Scatter3d(
    x=skaliere(x_werte),
    y=skaliere(y_werte),
    z=skaliere(z_werte),
    mode="markers+text",
    text=namen,
    textposition=text_positionen,
    customdata=list(zip(x_werte, y_werte, z_werte)),
    hovertemplate="<b>%{text}</b><br>Echte Koordinaten (Mio. Lj.):<br>X: %{customdata[0]}<br>Y: %{customdata[1]}<br>Z: %{customdata[2]}<extra></extra>",
    marker=dict(size=7, color=farben)
)])

fig.update_layout(
    template="plotly_dark",
    height=650,
    scene=dict(
        xaxis_title="X (log Mio. Lj.)",
        yaxis_title="Y (log Mio. Lj.)",
        zaxis_title="Z (log Mio. Lj.)"
    )
)
st.plotly_chart(fig, width="stretch")


