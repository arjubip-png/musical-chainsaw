import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Mahindra University - School of Management",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .hero {
        padding: 50px;
        border-radius: 15px;
        background: linear-gradient(to right, #7b1113, #b22222);
        color: white;
        text-align: center;
    }
    .section {
        background-color: white;
        padding: 25px;
        border-radius: 12px;
        margin-top: 20px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero">
    <h1>Welcome to Mahindra University</h1>
    <h2>School of Management</h2>
    <p>Empowering Future Leaders through Innovation, Research, and Excellence</p>
</div>
""", unsafe_allow_html=True)

# About Section
st.markdown("""
<div class="section">
    <h2>About the School</h2>
    <p>
    The School of Management at Mahindra University focuses on developing
    responsible leaders equipped with analytical, strategic, and entrepreneurial
    skills. The institution blends academic excellence with industry-oriented
    learning to prepare students for the evolving global business landscape.
    </p>
</div>
""", unsafe_allow_html=True)

# Programs Section
st.markdown("""
<div class="section">
    <h2>Programs Offered</h2>
    <ul>
        <li>MBA - Master of Business Administration</li>
        <li>BBA - Bachelor of Business Administration</li>
        <li>PhD in Management</li>
        <li>Executive Education Programs</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# Features Section
col1, col2, col3 = st.columns(3)

with col1:
    st.info("📚 Industry-Oriented Curriculum")

with col2:
    st.success("🌍 Global Learning Exposure")

with col3:
    st.warning("💼 Strong Industry Connections")

# Research & Innovation
st.markdown("""
<div class="section">
    <h2>Research & Innovation</h2>
    <p>
    The School encourages interdisciplinary research in areas such as
    Organizational Behavior, Human Resource Management, AI in Management,
    Sustainability, and Strategic Leadership.
    </p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(
    "<center>© 2026 Mahindra University - School of Management</center>",
    unsafe_allow_html=True
)