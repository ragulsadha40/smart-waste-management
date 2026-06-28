import streamlit as st

st.set_page_config(
    page_title="Smart Waste Management System",
    page_icon="♻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#0F2027,#203A43,#2C5364);
}

[data-testid="stSidebar"]{
background:rgba(255,255,255,0.08);
backdrop-filter:blur(15px);
}

[data-testid="stSidebar"] *{
color:white;
}

#MainMenu{visibility:hidden;}
footer{visibility:hidden;}
header{visibility:hidden;}

.title{
text-align:center;
font-size:50px;
font-weight:bold;
color:white;
}

.subtitle{
text-align:center;
font-size:24px;
color:#dddddd;
}

.card{
background:rgba(255,255,255,0.12);
padding:20px;
border-radius:15px;
text-align:center;
color:white;
box-shadow:0px 5px 15px rgba(0,0,0,0.3);
}

</style>
""", unsafe_allow_html=True)

# ---------------- HOME ---------------- #

st.markdown("<h1 class='title'>♻ Smart Waste Management System</h1>", unsafe_allow_html=True)

st.markdown(
"<p class='subtitle'>Cleaner Cities Through Smart Waste Management</p>",
unsafe_allow_html=True
)

st.write("")

col1,col2,col3,col4=st.columns(4)

with col1:
    st.markdown("""
<div class="card">
<h2>150</h2>
<p>Total Bins</p>
</div>
""",unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="card">
<h2>12</h2>
<p>Collection Trucks</p>
</div>
""",unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="card">
<h2>8</h2>
<p>Overflow Alerts</p>
</div>
""",unsafe_allow_html=True)

with col4:
    st.markdown("""
<div class="card">
<h2>28 Tons</h2>
<p>Waste Collected</p>
</div>
""",unsafe_allow_html=True)

st.write("")

st.header("Project Overview")

st.write("""
The Smart Waste Management System improves waste collection by
predicting waste generation, identifying overflowing bins,
optimizing collection routes and supporting efficient
resource allocation using machine learning algorithms.
""")

st.header("Machine Learning Algorithms Used")

st.markdown("""
- Linear Regression
- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree
- Random Forest
- K-Means Clustering
- Principal Component Analysis (PCA)
""")

st.success("Welcome to the Smart Waste Management Dashboard.")
