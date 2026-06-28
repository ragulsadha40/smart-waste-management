import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Route Optimization",
    page_icon="🚛",
    layout="wide"
)

st.title("🚛 Route Optimization")

st.write("""
This page displays an optimized waste collection route for collection trucks.
""")

# ---------------- Sample Route Data ---------------- #

route_data = pd.DataFrame({
    "Location": ["Bin 1", "Bin 2", "Bin 3", "Bin 4", "Bin 5", "Bin 6"],
    "X": [2, 4, 6, 8, 7, 3],
    "Y": [2, 5, 4, 8, 2, 7]
})

st.subheader("📍 Waste Bin Locations")

st.dataframe(route_data, use_container_width=True)

# ---------------- Route Visualization ---------------- #

st.subheader("🗺️ Optimized Collection Route")

fig, ax = plt.subplots(figsize=(8,6))

ax.plot(
    route_data["X"],
    route_data["Y"],
    marker="o",
    linewidth=2
)

for i in range(len(route_data)):
    ax.text(
        route_data["X"][i],
        route_data["Y"][i],
        route_data["Location"][i]
    )

ax.set_xlabel("X Coordinate")
ax.set_ylabel("Y Coordinate")
ax.set_title("Collection Route")

st.pyplot(fig)

# ---------------- Route Summary ---------------- #

st.subheader("📊 Route Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Distance", "18.5 km")

with col2:
    st.metric("Estimated Time", "1 hr 20 min")

with col3:
    st.metric("Fuel Saved", "15%")

# ---------------- Recommendations ---------------- #

st.subheader("✅ Recommendations")

st.success("""
• Visit the bins in the displayed order.

• Prioritize overflowing bins.

• Avoid unnecessary travel.

• Follow the optimized route to reduce fuel consumption.
""")
