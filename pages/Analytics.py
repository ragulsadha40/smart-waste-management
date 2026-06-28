import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Analytics",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Smart Waste Management Analytics")

st.markdown("### Overall Waste Collection Performance")

# ================= KPI CARDS ================= #

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🗑 Waste Collected", "230 Tons")

with col2:
    st.metric("🚛 Collection Efficiency", "92%")

with col3:
    st.metric("🌱 Fuel Saved", "18%")

with col4:
    st.metric("🚨 Overflow Prevention", "88%")

st.divider()

# ================= DATA ================= #

days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
daily = [18,20,22,24,26,28,25]

months = ["Jan","Feb","Mar","Apr","May","Jun",
          "Jul","Aug","Sep","Oct","Nov","Dec"]

monthly = [120,135,145,155,165,175,185,190,200,210,220,230]

# ================= CHARTS ================= #

col1, col2 = st.columns(2)

with col1:

    st.subheader("📅 Daily Waste Collection")

    fig, ax = plt.subplots(figsize=(6,4))

    ax.plot(
        days,
        daily,
        marker="o",
        linewidth=3,
        color="green"
    )

    ax.set_xlabel("Day")
    ax.set_ylabel("Waste (Tons)")
    ax.grid(True)

    st.pyplot(fig)

with col2:

    st.subheader("📊 Monthly Waste Collection")

    fig2, ax2 = plt.subplots(figsize=(6,4))

    ax2.bar(
        months,
        monthly,
        color="orange"
    )

    ax2.set_xlabel("Month")
    ax2.set_ylabel("Waste (Tons)")

    st.pyplot(fig2)

st.divider()

# ================= PERFORMANCE ================= #

st.subheader("🚛 Collection Performance")

col1, col2 = st.columns(2)

with col1:
    st.progress(92)
    st.success("Overall Collection Efficiency : 92%")

with col2:
    st.progress(88)
    st.info("Overflow Prevention : 88%")

st.divider()

# ================= SUMMARY ================= #

st.subheader("📋 Analytics Summary")

st.success("""
✔ Daily waste collection has increased.

✔ Monthly waste collection is improving.

✔ Route optimization reduced fuel consumption.

✔ Overflow incidents have decreased.

✔ Overall collection efficiency reached 92%.

✔ Smart Waste Management System is operating efficiently.
""")
