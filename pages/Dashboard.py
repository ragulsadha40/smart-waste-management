import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Waste Management Dashboard")

st.markdown("### Waste Collection Overview")

# ---------------- KPI Cards ---------------- #

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🗑️ Total Bins", "150")

with col2:
    st.metric("🚛 Collection Trucks", "12")

with col3:
    st.metric("🚨 Overflow Alerts", "8")

with col4:
    st.metric("♻ Waste Collected", "28 Tons")

st.divider()

# ---------------- Monthly Waste Collection ---------------- #

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
waste = [18,20,22,24,26,28,30,29,31,33,32,35]

df = pd.DataFrame({
    "Month": months,
    "Waste (Tons)": waste
})

st.subheader("📈 Monthly Waste Collection")

fig, ax = plt.subplots(figsize=(10,4))
ax.bar(df["Month"], df["Waste (Tons)"])
ax.set_xlabel("Month")
ax.set_ylabel("Waste (Tons)")
ax.set_title("Monthly Waste Collection")

st.pyplot(fig)

st.divider()

# ---------------- Waste Distribution ---------------- #

st.subheader("♻ Waste Distribution")

labels = ["Organic", "Plastic", "Paper", "Glass", "Metal"]
sizes = [40,25,18,10,7]

fig2, ax2 = plt.subplots(figsize=(6,6))

ax2.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

ax2.axis("equal")

st.pyplot(fig2)

st.divider()

# ---------------- Collection Efficiency ---------------- #

st.subheader("🚛 Collection Efficiency")

st.progress(90)

st.success("Overall Collection Efficiency : 90%")

st.divider()

# ---------------- Today's Summary ---------------- #

st.subheader("📋 Today's Summary")

st.info("""
🗑️ Total Waste Collected : 28 Tons

🚛 Active Collection Trucks : 12

🚨 Overflow Alerts : 8

🌱 Estimated Fuel Saving : 18%

♻ Collection Efficiency : 90%
""")
