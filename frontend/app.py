import streamlit as st
import pandas as pd
import joblib
import os


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Customer Churn Predictor",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# CONSTANTS
# ============================================================

USD_TO_INR = 84.0

MODEL_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "model",
    "churn_model.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()
except Exception as e:
    st.error("❌ Unable to load the churn model.")
    st.error(f"Error: {e}")
    st.info("Please make sure model/churn_model.pkl exists.")
    st.stop()


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    /* --------------------------------------------------------
       MAIN APPLICATION
    -------------------------------------------------------- */

    .stApp {
        background: linear-gradient(
            135deg,
            #f8fafc 0%,
            #eef2ff 100%
        );
    }

    .block-container {
        max-width: 1200px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }


    /* --------------------------------------------------------
       TITLES
    -------------------------------------------------------- */

    .main-title {
        text-align: center;
        font-size: 48px;
        font-weight: 800;
        color: #1e3a8a !important;
        margin-bottom: 8px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #475569 !important;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 27px;
        font-weight: 750;
        color: #1e1b4b !important;
        margin-top: 15px;
        margin-bottom: 15px;
    }


    /* --------------------------------------------------------
       ALL STREAMLIT METRICS
    -------------------------------------------------------- */

    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.85) !important;
        border-radius: 16px !important;
        padding: 18px !important;
        border: 1px solid #dbeafe !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05) !important;
    }

    div[data-testid="stMetric"] * {
        color: #1e293b !important;
    }

    div[data-testid="stMetricLabel"] {
        color: #475569 !important;
    }

    div[data-testid="stMetricLabel"] * {
        color: #475569 !important;
        font-weight: 600 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #1e293b !important;
    }

    div[data-testid="stMetricValue"] * {
        color: #1e293b !important;
        font-weight: 800 !important;
    }


    /* --------------------------------------------------------
       RESULT BOXES
    -------------------------------------------------------- */

    .prediction-box {
        padding: 25px;
        border-radius: 18px;
        text-align: center;
        margin: 20px 0;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
    }

    .churn-box {
        background: linear-gradient(
            135deg,
            #fff1f2,
            #ffe4e6
        );
        border: 2px solid #fb7185;
    }

    .safe-box {
        background: linear-gradient(
            135deg,
            #ecfdf5,
            #d1fae5
        );
        border: 2px solid #34d399;
    }

    .prediction-title {
        font-size: 30px;
        font-weight: 800;
        color: #1e293b !important;
    }

    .prob-card {
        background: white !important;
        padding: 25px;
        border-radius: 18px;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
        border: 1px solid #e2e8f0;
    }

    .prob-value {
        font-size: 38px;
        font-weight: 800;
        color: #1e3a8a !important;
    }


    /* --------------------------------------------------------
       BUSINESS RECOMMENDATION
    -------------------------------------------------------- */

    .recommendation-box {
        background: #fefce8 !important;
        border: 2px solid #fde68a !important;
        border-radius: 18px;
        padding: 25px;
        margin-top: 15px;
    }

    .recommendation-box,
    .recommendation-box * {
        color: #334155 !important;
    }


    /* --------------------------------------------------------
       STREAMLIT ALERTS
    -------------------------------------------------------- */

    div[data-testid="stAlert"] {
        color: #1e293b !important;
    }

    div[data-testid="stAlert"] * {
        color: #1e293b !important;
    }


    /* --------------------------------------------------------
       NORMAL TEXT
    -------------------------------------------------------- */

    p {
        color: #334155;
    }

    label {
        color: #334155 !important;
    }


    /* --------------------------------------------------------
       BUTTON
    -------------------------------------------------------- */

    .stButton > button {
        width: 100%;
        height: 3.2em;
        border-radius: 12px;
        font-size: 18px;
        font-weight: 700;
    }


    /* --------------------------------------------------------
       FOOTER
    -------------------------------------------------------- */

    .footer {
        text-align: center;
        color: #64748b !important;
        margin-top: 45px;
        padding-top: 20px;
        border-top: 1px solid #cbd5e1;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">📊 AI Customer Churn Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Predict whether a customer is likely to leave your service using Machine Learning'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# CUSTOMER INFORMATION
# ============================================================

st.markdown(
    '<div class="section-title">👤 Customer Information</div>',
    unsafe_allow_html=True
)

st.write("Enter the customer's personal and service information.")


col1, col2, col3 = st.columns(3)


with col1:

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    senior_citizen = st.selectbox(
        "Senior Citizen",
        ["No", "Yes"]
    )

    partner = st.selectbox(
        "Partner",
        ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Dependents",
        ["Yes", "No"]
    )

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=100,
        value=1,
        step=1
    )


with col2:

    phone_service = st.selectbox(
        "Phone Service",
        ["Yes", "No"]
    )

    multiple_lines = st.selectbox(
        "Multiple Lines",
        ["No", "Yes", "No phone service"]
    )

    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

    online_security = st.selectbox(
        "Online Security",
        ["No", "Yes", "No internet service"]
    )

    online_backup = st.selectbox(
        "Online Backup",
        ["No", "Yes", "No internet service"]
    )


with col3:

    device_protection = st.selectbox(
        "Device Protection",
        ["No", "Yes", "No internet service"]
    )

    tech_support = st.selectbox(
        "Tech Support",
        ["No", "Yes", "No internet service"]
    )

    streaming_tv = st.selectbox(
        "Streaming TV",
        ["No", "Yes", "No internet service"]
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["No", "Yes", "No internet service"]
    )

    contract = st.selectbox(
        "Contract",
        [
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )


# ============================================================
# BILLING INFORMATION
# ============================================================

st.markdown(
    '<div class="section-title">💳 Billing Information</div>',
    unsafe_allow_html=True
)

bill_col1, bill_col2, bill_col3 = st.columns(3)


with bill_col1:

    paperless_billing = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )


with bill_col2:

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )


with bill_col3:

    monthly_charges_inr = st.number_input(
        "Monthly Charges (₹)",
        min_value=0.0,
        max_value=100000.0,
        value=2500.0,
        step=100.0
    )

    total_charges_inr = st.number_input(
        "Total Charges (₹)",
        min_value=0.0,
        max_value=1000000.0,
        value=2500.0,
        step=100.0
    )


# Convert INR to USD for the original Telco model
monthly_charges_usd = monthly_charges_inr / USD_TO_INR
total_charges_usd = total_charges_inr / USD_TO_INR


# ============================================================
# PREDICTION BUTTON
# ============================================================

st.divider()

predict_button = st.button(
    "🔮 Predict Customer Churn",
    type="primary"
)


# ============================================================
# PREDICTION
# ============================================================

if predict_button:

    try:

        # ----------------------------------------------------
        # CREATE INPUT DATAFRAME
        # ----------------------------------------------------

        customer_data = pd.DataFrame(
            {
                "gender": [gender],
                "SeniorCitizen": [
                    1 if senior_citizen == "Yes" else 0
                ],
                "Partner": [partner],
                "Dependents": [dependents],
                "tenure": [tenure],
                "PhoneService": [phone_service],
                "MultipleLines": [multiple_lines],
                "InternetService": [internet_service],
                "OnlineSecurity": [online_security],
                "OnlineBackup": [online_backup],
                "DeviceProtection": [device_protection],
                "TechSupport": [tech_support],
                "StreamingTV": [streaming_tv],
                "StreamingMovies": [streaming_movies],
                "Contract": [contract],
                "PaperlessBilling": [paperless_billing],
                "PaymentMethod": [payment_method],
                "MonthlyCharges": [monthly_charges_usd],
                "TotalCharges": [total_charges_usd]
            }
        )


        # ----------------------------------------------------
        # PREDICT
        # ----------------------------------------------------

        prediction = model.predict(customer_data)

        prediction_value = int(prediction[0])


        # ----------------------------------------------------
        # PROBABILITY
        # ----------------------------------------------------

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(customer_data)[0]

            if len(probabilities) >= 2:
                no_churn_probability = float(probabilities[0])
                churn_probability = float(probabilities[1])
            else:
                churn_probability = float(probabilities[0])
                no_churn_probability = 1 - churn_probability

        else:

            churn_probability = float(prediction_value)
            no_churn_probability = 1 - churn_probability


        # ----------------------------------------------------
        # DISPLAY RESULT
        # ----------------------------------------------------

        if prediction_value == 1:

            st.markdown(
                f"""
                <div class="prediction-box churn-box">
                    <div class="prediction-title">
                        🔴 HIGH RISK
                    </div>
                    <h3 style="color:#dc2626 !important;">
                        Churn probability is
                        {churn_probability * 100:.2f}%
                    </h3>
                    <p style="color:#475569 !important;">
                        This customer is likely to leave the service.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f"""
                <div class="prediction-box safe-box">
                    <div class="prediction-title">
                        🟢 LOW RISK
                    </div>
                    <h3 style="color:#059669 !important;">
                        Churn probability is
                        {churn_probability * 100:.2f}%
                    </h3>
                    <p style="color:#475569 !important;">
                        This customer is likely to remain with the service.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )


        # ====================================================
        # PROBABILITY CARDS
        # ====================================================

        st.markdown(
            '<div class="section-title">📈 Prediction Probability</div>',
            unsafe_allow_html=True
        )

        p1, p2 = st.columns(2)

        with p1:

            st.markdown(
                f"""
                <div class="prob-card">
                    <p style="color:#475569 !important;">
                        Probability of Staying
                    </p>
                    <div class="prob-value">
                        {no_churn_probability * 100:.2f}%
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with p2:

            st.markdown(
                f"""
                <div class="prob-card">
                    <p style="color:#475569 !important;">
                        Probability of Churning
                    </p>
                    <div class="prob-value">
                        {churn_probability * 100:.2f}%
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )


        # ====================================================
        # CUSTOMER SUMMARY
        # ====================================================

        st.markdown(
            '<div class="section-title">📋 Customer Summary</div>',
            unsafe_allow_html=True
        )

        s1, s2, s3 = st.columns(3)


        with s1:

            st.metric(
                "Gender",
                gender
            )

            st.metric(
                "Tenure",
                f"{tenure} months"
            )

            st.metric(
                "Contract",
                contract
            )


        with s2:

            st.metric(
                "Monthly Charges",
                f"₹{monthly_charges_inr:,.2f}"
            )

            st.metric(
                "Total Charges",
                f"₹{total_charges_inr:,.2f}"
            )

            st.metric(
                "Internet Service",
                internet_service
            )


        with s3:

            st.metric(
                "Payment Method",
                payment_method
            )

            st.metric(
                "Phone Service",
                phone_service
            )

            st.metric(
                "Paperless Billing",
                paperless_billing
            )


        # ====================================================
        # BUSINESS RECOMMENDATION
        # ====================================================

        st.markdown(
            '<div class="section-title">💡 Business Recommendation</div>',
            unsafe_allow_html=True
        )


        if churn_probability >= 0.70:

            recommendation = """
            <div class="recommendation-box">
                <strong>Recommended actions:</strong>

                <ul>
                    <li>Offer a personalized discount</li>
                    <li>Provide loyalty benefits</li>
                    <li>Contact the customer proactively</li>
                    <li>Offer a better contract plan</li>
                    <li>Provide additional customer support</li>
                </ul>
            </div>
            """

        elif churn_probability >= 0.40:

            recommendation = """
            <div class="recommendation-box">
                <strong>Recommended actions:</strong>

                <ul>
                    <li>Monitor the customer closely</li>
                    <li>Send personalized offers</li>
                    <li>Improve customer support</li>
                    <li>Encourage longer-term contracts</li>
                </ul>
            </div>
            """

        else:

            recommendation = """
            <div class="recommendation-box">
                <strong>Recommended actions:</strong>

                <ul>
                    <li>Continue providing good service</li>
                    <li>Consider loyalty rewards</li>
                    <li>Encourage continued subscription</li>
                </ul>
            </div>
            """


        st.markdown(
            recommendation,
            unsafe_allow_html=True
        )


    # ========================================================
    # ERROR HANDLING
    # ========================================================

    except Exception as e:

        st.error("❌ Prediction failed.")

        st.error(str(e))

        st.info(
            "Please make sure churn_model.pkl is present in the "
            "model folder and matches the training data."
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        AI Customer Churn Predictor • Machine Learning Project
    </div>
    """,
    unsafe_allow_html=True
)