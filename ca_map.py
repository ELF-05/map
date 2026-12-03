import pandas as pd
import plotly.graph_objects as go

cities = pd.DataFrame({
    "city": [
        "Los Angeles",
        "San Francisco",
        "San Diego",
        "San Jose",
        "Sacramento",
        "Fresno",
    ],
    "lat": [34.0522, 37.7749, 32.7157, 37.3382, 38.5816, 36.7378],
    "lon": [-118.2437, -122.4194, -117.1611, -121.8863, -121.4944, -119.7871],
    "pop_m": [3.8, 0.8, 1.4, 1.0, 0.5, 0.54],
})

fig = go.Figure()

fig.add_trace(
    go.Scattermap(
        lat=cities["lat"],
        lon=cities["lon"],
        mode="markers+text",
        text=cities["city"],
        textposition="top center",
        textfont=dict(size=13, color="#111827"),
        marker=dict(
            size=cities["pop_m"] * 6 + 10,
            color="#ef4444",
            opacity=0.9,
        ),
        hovertemplate=(
            "<b>%{text}</b><br>"
            "Population: ~%{customdata:.2f}M<br>"
            "Lat: %{lat:.4f}, Lon: %{lon:.4f}"
            "<extra></extra>"
        ),
        customdata=cities["pop_m"],
        name="Major Cities",
    )
)

fig.update_layout(
    title=dict(
        text="California — Real Map View",
        font=dict(size=20),
        x=0.02,
    ),
    map=dict(
        # เลือกสไตล์แผนที่จริงได้ เช่น "open-street-map", "carto-positron", "carto-darkmatter"
        style="open-street-map",
        center=dict(lat=36.8, lon=-119.4),
        zoom=5.2,
    ),
    margin=dict(l=0, r=0, t=50, b=0),
    height=750,
)

fig.show()