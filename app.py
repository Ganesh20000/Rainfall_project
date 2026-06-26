import streamlit as st
import numpy as np
import pickle

# ─── Load your trained model ──────────────────────────────
# model = pickle.load(open('model.pkl', 'rb'))
# imputer = pickle.load(open('imputer.pkl', 'rb'))
# scaler = pickle.load(open('scaler.pkl', 'rb'))

# ─── Page Config ──────────────────────────────────────────
st.set_page_config(page_title="Rainfall Predictor", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: white; }
    .stSelectbox label, .stSlider label, .stNumberInput label {
        color: white; font-weight: 600;
    }
    div[data-baseweb="select"] {
        background-color: #1e2130; border-radius: 8px;
    }
    .predict-btn button {
        background-color: #4f8ef7;
        color: white;
        font-size: 18px;
        width: 100%;
        border-radius: 10px;
        padding: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# ─── Title ────────────────────────────────────────────────
st.markdown("# 🌧️ Rainfall Predictor")
st.markdown("---")

# ─── Input Fields ─────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    pressure      = st.number_input("Pressure (hPa)",       min_value=900.0,  max_value=1100.0, value=1013.0, step=0.1)
    maxtemp       = st.number_input("Max Temperature (°C)", min_value=-10.0,  max_value=60.0,   value=30.0,   step=0.1)
    temperature   = st.number_input("Temperature (°C)",     min_value=-10.0,  max_value=60.0,   value=25.0,   step=0.1)
    mintemp       = st.number_input("Min Temperature (°C)", min_value=-10.0,  max_value=60.0,   value=20.0,   step=0.1)
    dewpoint      = st.number_input("Dew Point (°C)",       min_value=-10.0,  max_value=40.0,   value=15.0,   step=0.1)
    humidity      = st.slider("Humidity (%)",               min_value=0,      max_value=100,    value=60)

with col2:
    cloud         = st.slider("Cloud Cover (oktas)",        min_value=0,      max_value=8,      value=4)
    sunshine      = st.number_input("Sunshine (hours)",     min_value=0.0,    max_value=24.0,   value=6.0,    step=0.1)
    winddirection = st.selectbox("Wind Direction (°)",      options=list(range(0, 361, 10)))
    windspeed     = st.number_input("Wind Speed (km/h)",    min_value=0.0,    max_value=200.0,  value=20.0,   step=0.1)
    day           = st.selectbox("Day of Week",             options=['Monday','Tuesday','Wednesday',
                                                                      'Thursday','Friday','Saturday','Sunday'])

st.markdown("---")

# ─── Day Encoding ─────────────────────────────────────────
day_map = {'Monday':0, 'Tuesday':1, 'Wednesday':2,
           'Thursday':3, 'Friday':4, 'Saturday':5, 'Sunday':6}
day_encoded = day_map[day]

# ─── Predict Button ───────────────────────────────────────
st.markdown('<div class="predict-btn">', unsafe_allow_html=True)
if st.button("🌧️ Predict Rainfall"):

    input_data = np.array([[pressure, maxtemp, temperature, mintemp,
                            dewpoint, humidity, cloud, sunshine,
                            winddirection, windspeed, day_encoded]])

    # ── Uncomment when model is loaded ──
    # input_data = imputer.transform(input_data)
    # input_data = scaler.transform(input_data)
    # prediction = model.predict(input_data)[0]
    # probability = model.predict_proba(input_data)[0][1]

    # ── Demo output (remove when model loaded) ──
    prediction  = 1 if humidity > 70 and cloud > 5 else 0
    probability = humidity / 100

    st.markdown("---")
    if prediction == 1:
        st.markdown("## ✅ Rainfall Predicted!")
        st.error(f"🌧️ It will **RAIN** with **{probability*100:.1f}%** probability")
    else:
        st.markdown("## ☀️ No Rainfall Predicted")
        st.success(f"☀️ It will **NOT RAIN** with **{(1-probability)*100:.1f}%** confidence")

    # ── Probability Bar ──
    st.markdown("### Rainfall Probability")
    st.progress(probability)

st.markdown('</div>', unsafe_allow_html=True)