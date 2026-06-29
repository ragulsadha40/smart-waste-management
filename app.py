import streamlit as st

# ---------------------- PAGE CONFIG ----------------------
st.set_page_config(
    page_title="Smart Waste Management System",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------- CUSTOM CSS (FIXED SIDEBAR ICON) ----------------------
st.markdown("""
<style>
/* Make the background transparent to preserve the native navigation toggle button */
div[data-testid="stHeader"] {
    background-color: rgba(0, 0, 0, 0);
}

.main-title {
    text-align: center;
    color: #2E8B57;
    font-size: 42px;
    font-weight: bold;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    color: gray;
    font-size: 20px;
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------- HEADER ----------------------
st.markdown(
    "<h1 class='main-title'>♻ Smart Waste Management System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='sub-title'>Waste Collection & Route Optimization</p>",
    unsafe_allow_html=True
)

st.divider()

# ---------------------- INTRODUCTION ----------------------
col1, col2 = st.columns([2,1])

with col1:
    st.header("Welcome")
    st.write("""
The Smart Waste Management System helps municipalities and organizations
manage waste efficiently using Data Analytics.

The application includes:
• Upload Waste Dataset
• Dashboard
• Waste Prediction
• Route Optimization
• Analytics
""")

with col2:
    st.info("""
### Navigation

Use the sidebar links on the left to navigate between modules.
""")

st.divider()

# ---------------------- MODULES ----------------------
st.header("Available Modules")
c1, c2 = st.columns(2)

with c1:
    st.success("📂 Upload Dataset")
    st.write("Upload CSV datasets for waste analysis.")

    st.success("📊 Dashboard")
    st.write("View charts and statistics.")

    st.success("🤖 Waste Prediction")
    st.write("Predict waste generation using Machine Learning.")

with c2:
    st.success("🚛 Route Optimization")
    st.write("Find the best waste collection routes.")

    st.success("📈 Analytics")
    st.write("Generate reports and insights.")

    st.success("♻ Smart Waste Management")
    st.write("Improve operational efficiency.")

st.divider()

st.header("Project Workflow")
st.write("""
1️⃣ Upload Dataset
⬇
2️⃣ Explore Dashboard
⬇
3️⃣ Predict Waste Generation
⬇
4️⃣ Optimize Collection Route
⬇
5️⃣ Analyze Results
""")

st.divider()
st.success("✅ Use the sidebar to navigate between all project pages.")
st.caption("Developed using Python, Streamlit, Machine Learning & Data Analytics")
