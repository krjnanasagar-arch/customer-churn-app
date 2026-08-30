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
# FASTAPI URL
# ============================================================

API_URL = "http://127.0.0.1:8000/predict"


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #f5f7ff 0%,
            #eef2ff 100%
        );
    }

    .main-title {
        text-align: center;
        font-size: 48px;
        font-weight: 800;
        color: #312e81;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #64748b;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 27px;
        font-weight: 750;
        color: #1e1b4b;
        margin-top: 15px;
        margin-bottom: 15px;
    }

    .result-box {
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        margin-top: 25px;
        margin-bottom: 25px;
    }

    .high-risk {
        background: #ffe4e6;
        border: 2px solid #fb7185;
    }

    .low-risk {
        background: #dcfce7;
        border: 2px solid #22c55e;
    }

    .result-title {
        font-size: 30px;
        font-weight: 800;
    }

    .probability {
        font-size: 42px;
        font-weight: 800;
        margin-top: 10px;
    }

    .info-box {
        background: white;
        padding: 25px;
        border-radius: 18px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.06);
        border: 1px solid #e2e8f0;
        margin-top: 20px;
    }

    .footer {
        text-align: center;
        color: #64748b;
        margin-top: 45px;
        padding-top: 20px;
        border-top: 1px solid #cbd5e1;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# TITLE
# ============================================================

st.markdown(
    '<div class="main-title">📊 AI Customer Churn Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Predict whether a customer is likely to leave the service using Machine Learning'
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

st.write(
    "Enter the customer's personal and service information."
)


# ============================================================
# ROW 1
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

with col2:

    senior_citizen = st.selectbox(
        "Senior Citizen",
        [0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

with col3:

    partner = st.selectbox(
        "Partner",
        ["Yes", "No"]
    )


# ============================================================
# ROW 2
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    dependents = st.selectbox(
        "Dependents",
        ["Yes", "No"]
    )

with col2:

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=100,
        value=12,
        step=1
    )

with col3:

    phone_service = st.selectbox(
        "Phone Service",
        ["Yes", "No"]
    )


# ============================================================
# ROW 3
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    multiple_lines = st.selectbox(
        "Multiple Lines",
        ["Yes", "No", "No phone service"]
    )

with col2:

    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

with col3:

    online_security = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"]
    )


# ============================================================
# ROW 4
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    online_backup = st.selectbox(
        "Online Backup",
        ["Yes", "No", "No internet service"]
    )

with col2:

    device_protection = st.selectbox(
        "Device Protection",
        ["Yes", "No", "No internet service"]
    )

with col3:

    tech_support = st.selectbox(
        "Tech Support",
        ["Yes", "No", "No internet service"]
    )


# ============================================================
# ROW 5
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    streaming_tv = st.selectbox(
        "Streaming TV",
        ["Yes", "No", "No internet service"]
    )

with col2:

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["Yes", "No", "No internet service"]
    )

with col3:

    contract = st.selectbox(
        "Contract",
        [
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )


# ============================================================
# ROW 6
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    paperless_billing = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )

with col2:

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

with col3:

    monthly_charges = st.number_input(
        "Monthly Charges (₹)",
        min_value=0.0,
        max_value=10000.0,
        value=2500.0,
        step=100.0
    )


# ============================================================
# TOTAL CHARGES
# ============================================================

total_charges = st.number_input(
    "Total Charges (₹)",
    min_value=0.0,
    max_value=1000000.0,
    value=2500.0,
    step=500.0
)


st.divider()


# ============================================================
# PREDICT BUTTON
# ============================================================

st.markdown(
    '<div class="section-title">🤖 Churn Prediction</div>',
    unsafe_allow_html=True
)

predict_button = st.button(
    "🔮 Predict Customer Churn",
    use_container_width=True,
    type="primary"
)


# ============================================================
# PREDICTION
# ============================================================

if predict_button:

    # --------------------------------------------------------
    # Prepare data for FastAPI
    # --------------------------------------------------------

    customer_payload = {

        "gender": gender,

        "senior_citizen": senior_citizen,

        "partner": partner,

        "dependents": dependents,

        "tenure": tenure,

        "phone_service": phone_service,

        "multiple_lines": multiple_lines,

        "internet_service": internet_service,

        "online_security": online_security,

        "online_backup": online_backup,

        "device_protection": device_protection,

        "tech_support": tech_support,

        "streaming_tv": streaming_tv,

        "streaming_movies": streaming_movies,

        "contract": contract,

        "paperless_billing": paperless_billing,

        "payment_method": payment_method,

        "monthly_charges": monthly_charges,

        "total_charges": total_charges

    }


    # --------------------------------------------------------
    # Call FastAPI
    # --------------------------------------------------------

    try:

        with st.spinner("Analyzing customer information..."):

            response = requests.post(
                API_URL,
                json=customer_payload,
                timeout=30
            )


        # ----------------------------------------------------
        # Check response
        # ----------------------------------------------------

        response.raise_for_status()

        result = response.json()


        # ----------------------------------------------------
        # Get result
        # ----------------------------------------------------

        prediction = result["prediction"]

        churn_probability = result[
            "churn_probability_percentage"
        ]

        no_churn_probability = result[
            "no_churn_probability_percentage"
        ]


        # ====================================================
        # HIGH RISK
        # ====================================================

        if prediction == 1:

            st.markdown(
                f"""
                <div class="result-box high-risk">

                    <div class="result-title">
                        🔴 HIGH RISK
                    </div>

                    <div class="probability">
                        {churn_probability:.2f}%
                    </div>

                    <p>
                        Churn Probability
                    </p>

                    <p>
                        This customer is likely to leave the service.
                    </p>

                </div>
                """,
                unsafe_allow_html=True
            )


        # ====================================================
        # LOW RISK
        # ====================================================

        else:

            st.markdown(
                f"""
                <div class="result-box low-risk">

                    <div class="result-title">
                        🟢 LOW RISK
                    </div>

                    <div class="probability">
                        {no_churn_probability:.2f}%
                    </div>

                    <p>
                        Probability of Staying
                    </p>

                    <p>
                        This customer is likely to remain with the service.
                    </p>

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


        col1, col2, col3 = st.columns(3)


        with col1:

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


        with col2:

            st.metric(
                "Monthly Charges",
                f"₹{monthly_charges:,.2f}"
            )

            st.metric(
                "Total Charges",
                f"₹{total_charges:,.2f}"
            )

            st.metric(
                "Internet Service",
                internet_service
            )


        with col3:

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
            '<div class="section-title">'
            '💡 Business Recommendation'
            '</div>',
            unsafe_allow_html=True
        )


        if prediction == 1:

            st.warning(
                """
                Recommended actions:

                • Offer a personalized discount

                • Provide loyalty benefits

                • Contact the customer proactively

                • Consider a better contract plan

                • Provide additional service support
                """
            )

        else:

            st.success(
                """
                Recommended actions:

                • Continue providing good service

                • Maintain customer engagement

                • Offer loyalty rewards

                • Recommend suitable additional services
                """
            )


    # ========================================================
    # CONNECTION ERROR
    # ========================================================

    except requests.exceptions.ConnectionError:

        st.error(
            "❌ Could not connect to the FastAPI backend."
        )

        st.info(
            "Please make sure FastAPI is running at "
            "http://127.0.0.1:8000"
        )


    # ========================================================
    # OTHER ERROR
    # ========================================================

    except requests.exceptions.RequestException as e:

        st.error(
            "❌ Request failed."
        )

        st.error(
            str(e)
        )


    except Exception as e:

        st.error(
            "❌ Prediction failed."
        )

        st.error(
            str(e)
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        AI Customer Churn Predictor • Machine Learning Deployment
    </div>
    """,
    unsafe_allow_html=True
)