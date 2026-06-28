import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

st.set_page_config(
    page_title="Prediction",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Waste Prediction")

st.write("""
Enter the population to predict the estimated waste generation.
""")

# ---------------- Training Data ---------------- #

population = np.array([
    1000, 2000, 3000, 4000,
    5000, 6000, 7000, 8000
]).reshape(-1,1)

waste = np.array([
    8, 15, 22, 30,
    38, 45, 52, 60
])

model = LinearRegression()
model.fit(population, waste)

# ---------------- User Input ---------------- #

st.subheader("Enter Details")

population_input = st.number_input(
    "Population",
    min_value=100,
    max_value=100000,
    value=3000,
    step=100
)

area = st.selectbox(
    "Area Type",
    [
        "Residential",
        "Commercial",
        "Industrial"
    ]
)

# ---------------- Prediction ---------------- #

if st.button("Predict Waste"):

    prediction = model.predict([[population_input]])[0]

    st.success(
        f"Estimated Waste Generation : {prediction:.2f} Tons"
    )

    if prediction < 20:
        st.info("Waste Level : Low")

    elif prediction < 40:
        st.warning("Waste Level : Medium")

    else:
        st.error("Waste Level : High")

# ---------------- Model Information ---------------- #

st.markdown("---")

st.subheader("Model Information")

st.write("""
**Algorithm Used:** Linear Regression

**Purpose**
- Predict future waste generation.
- Improve collection planning.
- Optimize resource allocation.

**Input**
- Population

**Output**
- Estimated Waste Generation (Tons)
""")
