import os
import streamlit as st
import joblib
import numpy as np
import pandas as pd
import plotly.express as px

# -------------------- CONFIG --------------------
MODEL_PATH = "churn_model.pkl"
DATA_PATH = "WA_Fn-UseC_-Telco-Customer-Churn.csv"  # Kaggle Telco CSV

# Load the saved pipeline (preprocessor + model)
model = joblib.load(MODEL_PATH)

# -------------------- THEME / CSS --------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0b0f16;
        color: #e6e6e6;
        font-family: 'Segoe UI', Tahoma, sans-serif;
    }
    h1 { color: #4db8ff; text-align: center; font-size: 2.5em; margin-bottom: 0.5em; }
    h2, h3 { color: #cccccc; }
    /* Force white labels */
    label, .stSelectbox label, .stNumberInput label { color: white !important; }

    /* Inputs text colors */
    div[data-baseweb="select"] span { color: white !important; }
    div[data-baseweb="input"] input { color: white !important; background-color: #161b22 !important; }
    div[data-baseweb="select"] div { background-color: #161b22 !important; }

    /* Buttons */
    div.stButton > button {
        background-color: #007acc; color: white; border-radius: 8px;
        height: 3em; width: 100%; font-size: 18px; font-weight: bold; border: none;
    }
    div.stButton > button:hover { background-color: #005fa3; border: 1px solid #ffffff; }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111827 !important; color: #ffffff !important;
        padding: 20px; border-right: 2px solid #007acc;
    }
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3 { color: #4db8ff !important; }
    .stSidebar .stMarkdown, 
    section[data-testid="stSidebar"] p, 
    section[data-testid="stSidebar"] li, 
    section[data-testid="stSidebar"] span { color: #ffffff !important; }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- SIDEBAR --------------------
st.sidebar.title("ℹ️ About this Project")
st.sidebar.info(
    """
    **Customer Churn Prediction**  
    - Dataset: Telco Customer Data  
    - Model: Machine Learning (Pipeline)  
    - Built with: Streamlit + Python  
    - Author: *Shaikh Mariya*  
    """
)

# Navigation
page = st.sidebar.radio("Navigate", ["🧮 Predict", "📈 Dashboard"])

# =====================================================
#                     PREDICT PAGE
# =====================================================
if page == "🧮 Predict":
    st.title("📊 Customer Churn Prediction App")
    st.write("Provide customer details below to predict churn:")

    # Inputs
    gender = st.selectbox("Gender", ["Female", "Male"])
    partner = st.selectbox("Partner", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["Yes", "No"])
    phone_service = st.selectbox("Phone Service", ["Yes", "No"])
    internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    payment_method = st.selectbox(
        "Payment Method",
        ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]
    )
    tenure = st.number_input("Tenure (months)", min_value=0, max_value=72, value=1)
    monthly_charges = st.number_input("Monthly Charges", min_value=0.0, max_value=200.0, value=50.0)
    total_charges = st.number_input("Total Charges", min_value=0.0, max_value=10000.0, value=100.0)

    # DataFrame for model
    input_data = pd.DataFrame({
        'gender': [gender],
        'Partner': [partner],
        'Dependents': [dependents],
        'PhoneService': [phone_service],
        'InternetService': [internet_service],
        'Contract': [contract],
        'PaymentMethod': [payment_method],
        'tenure': [tenure],
        'MonthlyCharges': [monthly_charges],
        'TotalCharges': [total_charges]
    })

    # Predict
    if st.button("🔮 Predict Churn"):
        pred = model.predict(input_data)[0]
        prob = model.predict_proba(input_data)[0][1]

        if pred == 1:
            st.error(f"⚠️ Customer is likely to churn. Probability: {prob:.2f}")
        else:
            st.success(f"✅ Customer is likely to stay. Probability: {prob:.2f}")

# =====================================================
#                    DASHBOARD PAGE
# =====================================================
else:
    st.title("📈 Customer Churn Dashboard")

    # Load dataset (from file or uploader)
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
    else:
        uploaded = st.file_uploader("Upload the Telco CSV", type=["csv"])
        if uploaded is None:
            st.warning("Place the Kaggle CSV in this folder or upload it here.")
            st.stop()
        df = pd.read_csv(uploaded)

    # Basic cleaning for TotalCharges
    if 'TotalCharges' in df.columns:
        df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df = df.dropna(subset=['TotalCharges'])

    # KPIs
    total_customers = len(df)
    churn_rate = (df['Churn'] == 'Yes').mean()
    avg_tenure = df['tenure'].mean()
    avg_monthly = df['MonthlyCharges'].mean()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Customers", f"{total_customers:,}")
    c2.metric("Churn Rate", f"{churn_rate:.1%}")
    c3.metric("Avg Tenure (mo)", f"{avg_tenure:.1f}")
    c4.metric("Avg Monthly $", f"{avg_monthly:.2f}")

    # 1) Churn distribution
    st.subheader("Churn Distribution")
    churn_counts = df['Churn'].value_counts().reset_index()
    churn_counts.columns = ['Churn', 'Count']
    fig1 = px.pie(churn_counts, names='Churn', values='Count', hole=0.35,
                  template='plotly_dark')
    st.plotly_chart(fig1, use_container_width=True)

    # 2) Churn rate by Contract
    st.subheader("Churn Rate by Contract Type")
    contract_rate = (pd.crosstab(df['Contract'], df['Churn'], normalize='index')['Yes'] * 100).reset_index()
    contract_rate.columns = ['Contract', 'ChurnRate']
    fig2 = px.bar(contract_rate, x='Contract', y='ChurnRate', text='ChurnRate',
                  labels={'ChurnRate': 'Churn Rate (%)'}, template='plotly_dark')
    fig2.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    st.plotly_chart(fig2, use_container_width=True)

    # 3) Churn rate by Internet Service
    st.subheader("Churn Rate by Internet Service")
    is_rate = (pd.crosstab(df['InternetService'], df['Churn'], normalize='index')['Yes'] * 100).reset_index()
    is_rate.columns = ['InternetService', 'ChurnRate']
    fig3 = px.bar(is_rate, x='InternetService', y='ChurnRate', text='ChurnRate',
                  labels={'ChurnRate': 'Churn Rate (%)'}, template='plotly_dark')
    fig3.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    st.plotly_chart(fig3, use_container_width=True)

    # 4) Monthly Charges distribution by Churn
    st.subheader("Monthly Charges Distribution by Churn")
    fig4 = px.histogram(df, x='MonthlyCharges', color='Churn', nbins=40,
                        barmode='overlay', opacity=0.65, template='plotly_dark')
    st.plotly_chart(fig4, use_container_width=True)
