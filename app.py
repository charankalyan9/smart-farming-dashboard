import streamlit as st
import pandas as pd
import numpy as np
import pickle

# -------------------------------
# Premium UI Styling (Hackathon)
# -------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.main {
    background-color: #f7f9fc;
}

h1, h2, h3 {
    font-weight: 700;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
    text-align: center;
}

.metric-title {
    font-size: 14px;
    color: #6c757d;
}

.metric-value {
    font-size: 32px;
    font-weight: 700;
    color: #198754;
}

.section-card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.08);
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)
# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="Smart Farming Dashboard",
    layout="wide"
)

st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
    }
    .metric-container {
        padding: 15px;
        border-radius: 12px;
        background: white;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)
# -------------------------
# Load dataset
# -------------------------
@st.cache_data
def load_crop_data():
    return pd.read_csv("crop_data.csv")

crop_df = load_crop_data()

# -------------------------
# Load trained ML model
# -------------------------
model = pickle.load(open("yield_model.pkl", "rb"))

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("🌱 Smart Farming")
st.sidebar.markdown("### AI for Precision Agriculture")
st.sidebar.info(
    "Monitor crop health, predict yield, and optimize resources using AI & ML"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Farm Overview Dashboard",
        "Crop Health Analytics",
        "Yield Prediction Center",
        "Resource Management Hub",
        "AI Advisory & Assignment"
    ]
)

# =========================================================
# 1️⃣ FARM OVERVIEW DASHBOARD
# =========================================================
if page == "Farm Overview Dashboard":

    # ---------- Header ----------
    st.markdown("""
    <div class="section-card">
    <h1>🌾 Smart Farming & Precision Agriculture</h1>
    <p style="color:#6c757d;font-size:16px;">
    AI-powered crop monitoring, yield prediction & resource optimization
    </p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- STEP 10.3: PREMIUM METRIC CARDS ----------
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Avg Temperature (°C)</div>
            <div class="metric-value">{crop_df['temperature'].mean():.1f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Soil Moisture (%)</div>
            <div class="metric-value">{crop_df['soil_moisture'].mean():.1f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Avg Rainfall (mm)</div>
            <div class="metric-value">{crop_df['rainfall'].mean():.1f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Avg Yield</div>
            <div class="metric-value">{crop_df['yield'].mean():.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    # ---------- GRAPH SECTION (KEEP YOUR EXISTING GRAPH) ----------
    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    st.subheader("📈 Weekly Farm Trends")
    st.line_chart(
        crop_df[["temperature", "humidity", "soil_moisture", "rainfall"]]
    )

    st.markdown('</div>', unsafe_allow_html=True)
# =========================================================
# 2️⃣ CROP HEALTH ANALYTICS
# =========================================================
elif page == "Crop Health Analytics":
    st.title("🌿 Crop Health Analytics")

    selected_crop = st.selectbox(
        "Select Crop Type",
        crop_df["crop"].unique()
    )

    filtered = crop_df[crop_df["crop"] == selected_crop]

    col1, col2, col3 = st.columns(3)
    col1.metric("Avg Soil Moisture", round(filtered["soil_moisture"].mean(), 1))
    col2.metric("Avg Humidity", round(filtered["humidity"].mean(), 1))
    col3.metric("Avg Yield", round(filtered["yield"].mean(), 1))

    st.subheader("📊 Crop-wise Health Distribution")
    st.bar_chart(
        filtered.groupby("soil_type")["yield"].mean()
    )

    if filtered["soil_moisture"].mean() < 40:
        st.warning("⚠ Low soil moisture detected. Irrigation recommended.")
    else:
        st.success("✅ Crop health looks good.")

# =========================================================
# 3️⃣ YIELD PREDICTION CENTER (ML CORE)
# =========================================================
elif page == "Yield Prediction Center":
    st.title("📊 Yield Prediction Center")

    col1, col2 = st.columns(2)

    with col1:
        crop = st.selectbox("Crop Type", crop_df["crop"].unique())
        soil = st.selectbox("Soil Type", crop_df["soil_type"].unique())
        irrigation = st.selectbox("Irrigation Type", crop_df["irrigation_type"].unique())
        fertilizer = st.selectbox("Fertilizer Type", crop_df["fertilizer_type"].unique())
        area = st.slider("Area (Hectares)", 0.5, 5.0, 1.0)

    with col2:
        temperature = st.slider("Temperature (°C)", 20, 40, 30)
        humidity = st.slider("Humidity (%)", 30, 80, 60)
        soil_moisture = st.slider("Soil Moisture (%)", 30, 70, 50)
        rainfall = st.slider("Rainfall (mm)", 20, 150, 80)

    if st.button("🔍 Predict Yield"):
        input_df = pd.DataFrame([{
            "crop": crop,
            "soil_type": soil,
            "irrigation_type": irrigation,
            "fertilizer_type": fertilizer,
            "area_hectare": area,
            "temperature": temperature,
            "humidity": humidity,
            "soil_moisture": soil_moisture,
            "rainfall": rainfall
        }])

        prediction = model.predict(input_df)[0]

        st.success(f"🌾 Predicted Yield: {prediction:.2f}")

        st.markdown("### 🤖 AI Insight")
        if prediction < 400:
            st.warning("Low yield predicted. Improve irrigation and soil nutrients.")
        elif prediction < 650:
            st.info("Moderate yield expected. Optimize fertilizer usage.")
        else:
            st.success("Excellent yield predicted. Maintain current practices.")
# =========================================================
# 4️⃣ RESOURCE MANAGEMENT HUB
# =========================================================
elif page == "Resource Management Hub":
    st.title("⚙ Resource Management Hub")

    soil_m = st.slider("Current Soil Moisture (%)", 20, 80, 45)
    temp = st.slider("Current Temperature (°C)", 20, 45, 32)

    st.subheader("💡 Smart Recommendations")

    if soil_m < 40:
        st.warning("🚿 Increase irrigation (Drip/Sprinkler recommended).")
    else:
        st.success("✅ Soil moisture is optimal.")

    if temp > 35:
        st.warning("🌡 High temperature detected. Increase watering frequency.")
    else:
        st.success("🌤 Temperature is within safe range.")

    st.info("🌱 Fertilizer Tip: Use NPK or Organic fertilizer for balanced growth.")


# =========================================================
elif page == "AI Advisory & Assignment":

    st.markdown("""
    <div class="section-card">
    <h2>🤖 AI Advisory & Smart Assignment</h2>
    <p style="color:#6c757d;">
    Personalized AI-generated recommendations for precision farming
    </p>
    </div>
    """, unsafe_allow_html=True)

    # -------- USER INPUTS --------
    col1, col2 = st.columns(2)

    with col1:
        crop = st.selectbox("🌱 Crop Type", crop_df["crop"].unique())
        soil = st.selectbox("🪨 Soil Type", crop_df["soil_type"].unique())
        irrigation = st.selectbox("💧 Irrigation Type", crop_df["irrigation_type"].unique())

    with col2:
        fertilizer = st.selectbox("🧪 Fertilizer Type", crop_df["fertilizer_type"].unique())
        area = st.slider("📐 Area (Hectares)", 0.5, 10.0, 1.0)

    # -------- AI BUTTON --------
    if st.button("🚀 Generate AI Recommendation"):

        # Base ML Prediction
        input_df = pd.DataFrame([{
            "crop": crop,
            "soil_type": soil,
            "irrigation_type": irrigation,
            "fertilizer_type": fertilizer,
            "area_hectare": area,
            "temperature": crop_df["temperature"].mean(),
            "humidity": crop_df["humidity"].mean(),
            "soil_moisture": crop_df["soil_moisture"].mean(),
            "rainfall": crop_df["rainfall"].mean()
        }])

        predicted_yield = model.predict(input_df)[0]

        # -------- AI ADVISORY LOGIC --------
        irrigation_advice = (
            "Increase irrigation frequency"
            if irrigation == "Drip" and predicted_yield < 500
            else "Current irrigation strategy is optimal"
        )

        fertilizer_advice = (
            "Consider balanced NPK fertilization"
            if fertilizer == "Organic"
            else "Fertilizer choice is suitable"
        )

        soil_advice = (
            "Clay soil requires proper drainage monitoring"
            if soil == "Clay"
            else "Soil condition is favorable"
        )

        climate_risk = (
            "Moderate climate risk detected"
            if crop_df["rainfall"].mean() < 60
            else "Climate conditions are stable"
        )

        # -------- OUTPUT --------
        st.markdown("### 📊 AI Results")

        st.success(f"🌾 **Predicted Yield:** {predicted_yield:.0f} units")

        st.markdown(f"""
        <div class="section-card">
        <h4>🧠 AI Recommendations</h4>
        <ul>
            <li>💧 <b>Irrigation:</b> {irrigation_advice}</li>
            <li>🧪 <b>Fertilizer:</b> {fertilizer_advice}</li>
            <li>🪨 <b>Soil Health:</b> {soil_advice}</li>
            <li>🌦 <b>Climate Risk:</b> {climate_risk}</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

        # -------- GENAI EXPLANATION --------
        st.info(
            "🤖 **GenAI Explanation:** "
            "The AI combines machine learning yield prediction with rule-based agronomic "
            "knowledge to generate human-readable farming advice. This bridges data science "
            "and real-world agricultural decision-making."
        )