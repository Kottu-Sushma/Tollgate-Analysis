import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Tollgate Analysis", 
    page_icon="🚦", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS Styling
st.markdown("""
<style>
    .main {
        padding: 2rem;
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 50%, #43e97b 100%);
        border-radius: 20px;
    }

    .title-container {
        background: linear-gradient(135deg, rgba(79,172,254,0.2) 0%, rgba(0,242,254,0.2) 50%, rgba(67,233,123,0.2) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.2);
    }

    .stButton > button {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 50%, #43e97b 100%);
        color: white;
        font-size: 1.1rem;
        font-weight: bold;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        border: none;
        width: 100%;
        box-shadow: 0 4px 15px rgba(79,172,254,0.4);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(67,233,123,0.6);
    }

    .result-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
    }

    .result-item {
        background: rgba(255,255,255,0.2);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        font-size: 1.2rem;
    }

    .footer {
        text-align: center;
        margin-top: 2rem;
        color: white;
        background: linear-gradient(135deg, #4facfe 0%, #43e97b 100%);
        padding: 1rem;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("""
<div class="title-container">
    <h1 style="text-align:center;color:white;margin:0;">
        🚦 Tollgate Vehicle Analysis System
    </h1>
    <p style="text-align:center;color:white;margin-top:0.5rem;">
        Analyze vehicle count based on total vehicles and wheels
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# Input Section
col1, col2 = st.columns(2)

with col1:
    total_vehicles = st.number_input("Total Number of Vehicles", min_value=0, step=1)

with col2:
    total_wheels = st.number_input("Total Number of Wheels Counted", min_value=0, step=1)

# Button
if st.button("🔍 Analyze Vehicles"):

    four_wheelers = (total_wheels - 2 * total_vehicles) // 2
    two_wheelers = total_vehicles - four_wheelers

    if four_wheelers < 0 or two_wheelers < 0 or (2 * two_wheelers + 4 * four_wheelers != total_wheels):
        st.error("❌ Invalid Input! Please check the values.")
    else:
        st.success("✅ Analysis Completed Successfully!")

        st.markdown("""
        <div class="result-container">
            <h3 style="text-align:center;">📊 Analysis Results</h3>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        col1.markdown(f"""
        <div class="result-item" style="text-align:center;">
            🛵 <br><strong>{two_wheelers}</strong><br>Two Wheelers
        </div>
        """, unsafe_allow_html=True)

        col2.markdown(f"""
        <div class="result-item" style="text-align:center;">
            🚗 <br><strong>{four_wheelers}</strong><br>Four Wheelers
        </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
        <div class="result-item" style="text-align:center;">
            🚦 <br><strong>{total_vehicles}</strong><br>Total Vehicles
        </div>
        """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)
        st.balloons()

st.markdown("""
<div class="footer">
    Made with 🚗 using Streamlit | Tollgate Analysis System v1.0
</div>
""", unsafe_allow_html=True)