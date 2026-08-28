import streamlit as st
import requests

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
# SETTINGS
# ============================================================

API_URL = "https://customer-churn-app-1-xunu.onrender.com/predict"

# Approximate conversion used only for displaying Indian Rupees.
# The trained Telco model expects the original dataset's
# MonthlyCharges and TotalCharges values.
USD_TO_INR = 84.0


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #f5f7ff, #eef2ff);
    }

    /* Remove unnecessary top spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    /* Main title */
    .main-title {
        font-size: 48px;
        font-weight: 800;
        text-align: center;
        color: #312e81;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #64748b;
        margin-bottom: 30px;
    }

    /* Section heading */
    .section-title {
        font-size: 27px;
        font-weight: 750;
        color: #1e1b4b;
        margin-top: 15px;
        margin-bottom: 8px;
    }

    /* Info boxes */
    .info-box {
        background: white;
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 20px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.06);
        border: 1px solid #e2e8f0;
    }

    /* Prediction cards */
    .prediction-box {
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        margin-top: 25px;
        margin-bottom: 20px;
    }

    .churn-box {
        background: linear-gradient(135deg, #fff1f2, #ffe4e6);
        border: 2px solid #fb7185;
    }

    .safe-box {
        background: linear-gradient(135deg, #ecfdf5, #d1fae5);
        border: 2px solid #34d399;
    }

    .prediction-title {
        font-size: 30px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .prediction-description {
        font-size: 17px;
        color: #475569;
    }

    /* Probability cards */
    .prob-card {
        background: white;
        padding: 25px;
        border-radius: 18px;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0,0,0,0.06);
        border: 1px solid #e2e8f0;
    }

    .prob-title {
        font-size: 17px;
        color: #475569;
        margin-bottom: 8px;
    }

    .prob-value {
        font-size: 38px;
        font-weight: 800;
        color: #312e81;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #64748b;
        font-size: 14px;
        margin-top: 45px;
        padding-top: 20px;
        border-top: 1px solid #cbd5e1;
    }

    /* Button */
    div.stButton > button {
        width: 100%;
        border-radius: 12px;
        height: 3.2em;
        font-size: 18px;
        font-weight: 700;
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
        [0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

    partner = st.selectbox(
        "Partner",
        ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Dependents",
        ["Yes", "No"]
    )

with col2:

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=100,
        value=1,
        step=1
    )

    phone_service = st.selectbox(
        "Phone Service",
        ["Yes", "No"]
    )

    multiple_lines = st.selectbox(
        "Multiple Lines",
        ["Yes", "No"]
    )

    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

with col3:

    online_security = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"]
    )

    online_backup = st.selectbox(
        "Online Backup",
        ["Yes", "No", "No internet service"]
    )

    device_protection = st.selectbox(
        "Device Protection",
        ["Yes", "No", "No internet service"]
    )

    tech_support = st.selectbox(
        "Tech Support",
        ["Yes", "No", "No internet service"]
    )


# ============================================================
# STREAMING AND BILLING INFORMATION
# ============================================================

st.markdown(
    '<div class="section-title">📺 Services & Billing</div>',
    unsafe_allow_html=True
)

st.write("Enter the customer's subscription and billing details.")

col1, col2, col3 = st.columns(3)

with col1:

    streaming_tv = st.selectbox(
        "Streaming TV",
        ["Yes", "No", "No internet service"]
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["Yes", "No", "No internet service"]
    )

with col2:

    contract = st.selectbox(
        "Contract",
        [
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )

    paperless_billing = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )

with col3:

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )


# ============================================================
# INDIAN RUPEE BILLING
# ============================================================

st.markdown(
    '<div class="section-title">💰 Billing Amount</div>',
    unsafe_allow_html=True
)

st.info(
    "💡 Enter the customer's charges in Indian Rupees (₹). "
    "The application converts them internally to the format expected by the trained model."
)

col1, col2 = st.columns(2)

with col1:

    monthly_rupees = st.number_input(
        "Monthly Charges (₹)",
        min_value=0.0,
        max_value=100000.0,
        value=2500.0,
        step=100.0
    )

with col2:

    total_rupees = st.number_input(
        "Total Charges (₹)",
        min_value=0.0,
        max_value=1000000.0,
        value=monthly_rupees,
        step=500.0
    )


# Convert INR → USD for the model
monthly_charges = monthly_rupees / USD_TO_INR
total_charges = total_rupees / USD_TO_INR


st.caption(
    f"Model values: Monthly ${monthly_charges:.2f} | "
    f"Total ${total_charges:.2f}"
)


# ============================================================
# PREDICTION BUTTON
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">🤖 AI Prediction</div>',
    unsafe_allow_html=True
)

predict_button = st.button(
    "🔮 Predict Customer Churn",
    type="primary",
    use_container_width=True
)


# ============================================================
# SEND DATA TO FASTAPI
# ============================================================

if predict_button:

    customer_data = {
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }

    try:

        with st.spinner("🤖 AI model is analyzing the customer..."):

            response = requests.post(
                API_URL,
                json=customer_data,
                timeout=15
            )

        if response.status_code == 200:

            result = response.json()

            prediction = result.get(
                "prediction",
                "Unknown"
            )

            churn_probability = float(
                result.get("churn_probability", 0)
            )

            no_churn_probability = float(
                result.get("no_churn_probability", 0)
            )

            # ==================================================
            # PREDICTION RESULT
            # ==================================================

            if "CHURN" in prediction and "NOT" not in prediction:

                st.markdown(
                    """
                    <div class="prediction-box churn-box">
                        <div class="prediction-title">
                            🚨 Customer is likely to churn
                        </div>
                        <div class="prediction-description">
                            The AI model predicts that this customer may leave the service.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.warning(
                    "⚠️ This customer has a high risk of leaving. "
                    "Consider offering retention benefits or personalized support."
                )

            else:

                st.markdown(
                    """
                    <div class="prediction-box safe-box">
                        <div class="prediction-title">
                            🎉 Customer is likely to stay
                        </div>
                        <div class="prediction-description">
                            The AI model predicts that this customer is likely to continue using the service.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.success(
                    "✅ This customer has a lower risk of churn."
                )


            # ==================================================
            # PROBABILITY
            # ==================================================

            st.markdown(
                '<div class="section-title">📈 Prediction Probability</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    '<div class="prob-card">',
                    unsafe_allow_html=True
                )

                st.markdown(
                    '<div class="prob-title">🔴 Probability of Churn</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="prob-value">{churn_probability:.2f}%</div>',
                    unsafe_allow_html=True
                )

                st.progress(
                    min(max(churn_probability / 100, 0.0), 1.0)
                )

                st.markdown("</div>", unsafe_allow_html=True)


            with col2:

                st.markdown(
                    '<div class="prob-card">',
                    unsafe_allow_html=True
                )

                st.markdown(
                    '<div class="prob-title">🟢 Probability of No Churn</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="prob-value">{no_churn_probability:.2f}%</div>',
                    unsafe_allow_html=True
                )

                st.progress(
                    min(max(no_churn_probability / 100, 0.0), 1.0)
                )

                st.markdown("</div>", unsafe_allow_html=True)


            # ==================================================
            # RISK LEVEL
            # ==================================================

            st.markdown(
                '<div class="section-title">🚦 Customer Risk Level</div>',
                unsafe_allow_html=True
            )

            if churn_probability >= 70:

                st.error(
                    f"🔴 HIGH RISK — Churn probability is {churn_probability:.2f}%"
                )

            elif churn_probability >= 40:

                st.warning(
                    f"🟠 MEDIUM RISK — Churn probability is {churn_probability:.2f}%"
                )

            else:

                st.success(
                    f"🟢 LOW RISK — Churn probability is {churn_probability:.2f}%"
                )


            # ==================================================
            # CUSTOMER SUMMARY
            # ==================================================

            st.markdown(
                '<div class="section-title">📋 Customer Summary</div>',
                unsafe_allow_html=True
            )

            summary1, summary2, summary3 = st.columns(3)

            with summary1:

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

            with summary2:

                st.metric(
                    "Monthly Charges",
                    f"₹{monthly_rupees:,.2f}"
                )

                st.metric(
                    "Total Charges",
                    f"₹{total_rupees:,.2f}"
                )

                st.metric(
                    "Internet Service",
                    internet_service

                )

            with summary3:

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


            # ==================================================
            # BUSINESS RECOMMENDATION
            # ==================================================

            st.markdown(
                '<div class="section-title">💡 Business Recommendation</div>',
                unsafe_allow_html=True
            )

            if churn_probability >= 70:

                st.warning(
                    """
                    **Recommended actions:**
                    
                    • Offer a personalized discount  
                    • Provide loyalty benefits  
                    • Contact the customer proactively  
                    • Offer a better contract plan  
                    • Provide technical support if required
                    """
                )

            elif churn_probability >= 40:

                st.info(
                    """
                    **Recommended actions:**
                    
                    • Monitor the customer  
                    • Send personalized offers  
                    • Improve customer support  
                    • Encourage longer-term contracts
                    """
                )

            else:

                st.success(
                    """
                    **Recommended actions:**
                    
                    • Continue providing good service  
                    • Consider loyalty rewards  
                    • Encourage continued subscription
                    """
                )


        else:

            st.error(
                f"❌ API Error: {response.status_code}"
            )

            st.code(response.text)


    except requests.exceptions.ConnectionError:

        st.error(
            """
            ❌ Could not connect to the FastAPI server.

            Please make sure your API is running on:

            http://127.0.0.1:8000
            """
        )

    except requests.exceptions.Timeout:

        st.error(
            "⏳ The API took too long to respond. Please try again."
        )

    except Exception as e:

        st.error(
            f"❌ Something went wrong: {str(e)}"
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        📊 AI Customer Churn Predictor<br>
        Built using Python • Machine Learning • FastAPI • Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
