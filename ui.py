import streamlit as st
import pandas as pd
import numpy as np
import pickle
from mysql_helper import MYSQL_connection  # Use your updated class with 9 args

# ---------------- DB SETUP ----------------
db = MYSQL_connection(
    host="localhost",
    user="root",
    password="051102",
    database="diabetes_ai"
)

db.create_table()  # Ensure table exists

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Diabetes AI",
    page_icon="🩺",
    layout="wide"
)

# ---------------- PREMIUM UI CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}
.card {
    background: rgba(255,255,255,0.1);
    padding: 25px;
    border-radius: 20px;
    margin-bottom: 20px;
}
.stButton>button {
    background: linear-gradient(90deg,#00c6ff,#0072ff);
    color:white;
    font-size:18px;
    border-radius:12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<h1>🩺 Diabetes Prediction System</h1>", unsafe_allow_html=True)
st.caption("AI-powered health risk assessment")

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙️ Model Selection")
model_type = st.sidebar.radio(
    "Choose Model",
    ("ANN Model", "Regression Model")
)

model_file = "class.pkl" if model_type == "ANN Model" else "Reg.pkl"

# ---------------- LOAD MODEL ----------------
try:
    with open(model_file, "rb") as f:
        model = pickle.load(f)
    st.success(f"✅ {model_type} Loaded")
except Exception as e:
    st.error(f"Model Load Error: {e}")
    st.stop()

# ---------------- INPUT SECTION ----------------
st.markdown("<div class='card'><h2>Patient Details</h2></div>", unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", value=30, min_value=0, step=1)  # int
    hypertension = st.selectbox("Hypertension", [0, 1])
    heart_disease = st.selectbox("Heart Disease", [0, 1])
    smoking = st.selectbox("Smoking History (0=None, 4=Heavy)", [0, 1, 2, 3, 4])

with col2:
    bmi = st.number_input("BMI", value=25.0, min_value=0.0, step=0.1)      # float
    hba1c = st.number_input("HbA1c Level", value=5.5, min_value=0.0, step=0.1)  # float
    glucose = st.number_input("Blood Glucose Level", value=120, min_value=0, step=1)  # int

# ---------------- PREDICTION ----------------
if st.button("🔍 Predict"):
    test_data = np.array([[age, hypertension, heart_disease, smoking, bmi, hba1c, glucose]], dtype=np.float32)

    try:
        # Model prediction
        if model_type == "ANN Model":
            prob = float(model.predict(test_data)[0][0])
        else:
            prob = float(model.predict(test_data)[0])

        # Determine label
        result = "Positive" if prob > 0.5 else "Negative"

        # Insert into database
        db.insert_prediction(
            age, hypertension, heart_disease, smoking,
            bmi, hba1c, glucose, result, prob
        )

        # Display confidence and risk
        st.progress(int(prob * 100))
        st.caption(f"Confidence: {int(prob * 100)}%")
        if prob > 0.5:
            st.error("⚠️ High Risk of Diabetes")
        else:
            st.success("✅ No Significant Diabetes Risk")

        st.info("Prediction saved to database ✔")

    except Exception as e:
        st.error(f"Prediction Error: {e}")

# ---------------- DATA CHECK ----------------
if st.checkbox("📊 Show Saved Data"):
    try:
        conn = db.conn
        df = pd.read_sql("SELECT * FROM predictions", conn)
        st.dataframe(df)
    except Exception as e:
        st.error(f"Database Read Error: {e}")
