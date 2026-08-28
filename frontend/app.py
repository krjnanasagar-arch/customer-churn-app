import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="AI Customer Churn Predictor",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

USD_TO_INR = 84.0
MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model", "churn_model.pkl")

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #f5f7ff, #eef2ff); }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1200px; }
.main-title { font-size: 48px; font-weight: 800; text-align: center; color: #312e81; }
.subtitle { text-align: center; font-size: 18px; color: #64748b; margin-bottom: 30px; }
.section-title { font-size: 27px; font-weight: 750; color: #1e1b4b; margin-top: 15px; margin-bottom: 8px; }
.prediction-box { padding: 30px; border-radius: 20px; text-align: center; margin: 25px 0 20px; }
.churn-box { background: linear-gradient(135deg,#fff1f2,#ffe4e6); border: 2px solid #fb7185; }
.safe-box { background: linear-gradient(135deg,#ecfdf5,#d1fae5); border: 2px solid #34d399; }
.prediction-title { font-size: 30px; font-weight: 800; }
.prob-card { background: white; padding: 25px; border-radius: 18px; text-align: center; box-shadow: 0 5px 20px rgba(0,0,0,.06); border: 1px solid #e2e8f0; }
.prob-value { font-size: 38px; font-weight: 800; color: #312e81; }
div.stButton > button { width:100%; border-radius:12px; height:3.2em; font-size:18px; font-weight:700; }
.footer { text-align:center; color:#64748b; margin-top:45px; padding-top:20px; border-top:1px solid #cbd5e1; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">📊 AI Customer Churn Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Predict whether a customer is likely to leave your service using Machine Learning</div>', unsafe_allow_html=True)
st.divider()

st.markdown('<div class="section-title">👤 Customer Information</div>', unsafe_allow_html=True)
st.write("Enter the customer's personal and service information.")

col1, col2, col3 = st.columns(3)
with col1:
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior_citizen = st.selectbox("Senior Citizen", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    partner = st.selectbox("Partner", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["Yes", "No"])
with col2:
    tenure = st.number_input("Tenure (months)", min_value=0, max_value=100, value=1, step=1)
    phone_service = st.selectbox("Phone Service", ["Yes", "No"])
    multiple_lines = st.selectbox("Multiple Lines", ["Yes", "No"])
    internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
with col3:
    online_security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
    online_backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
    device_protection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
    tech_support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])

st.markdown('<div class="section-title">📺 Services & Billing</div>', unsafe_allow_html=True)
st.write("Enter the customer's subscription and billing details.")

col1, col2, col3 = st.columns(3)
with col1:
    streaming_tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
    streaming_movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])
with col2:
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])
with col3:
    payment_method = st.selectbox("Payment Method", [
        "Electronic check", "Mailed check",
        "Bank transfer (automatic)", "Credit card (automatic)"
    ])

st.markdown('<div class="section-title">💰 Billing Amount</div>', unsafe_allow_html=True)
st.info("💡 Enter charges in Indian Rupees (₹). The app converts them to the units used when the model was trained.")

col1, col2 = st.columns(2)
with col1:
    monthly_rupees = st.number_input("Monthly Charges (₹)", min_value=0.0, max_value=100000.0, value=2500.0, step=100.0)
with col2:
    total_rupees = st.number_input("Total Charges (₹)", min_value=0.0, max_value=1000000.0, value=2500.0, step=500.0)

monthly_charges = monthly_rupees / USD_TO_INR
total_charges = total_rupees / USD_TO_INR
st.caption(f"Model values: Monthly ${monthly_charges:.2f} | Total ${total_charges:.2f}")

st.divider()
st.markdown('<div class="section-title">🤖 AI Prediction</div>', unsafe_allow_html=True)

if st.button("🔮 Predict Customer Churn", type="primary", use_container_width=True):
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
        "TotalCharges": total_charges,
    }

    try:
        with st.spinner("🤖 AI model is analyzing the customer..."):
            input_df = pd.DataFrame([customer_data])
            prediction = model.predict(input_df)[0]

            churn_probability = 0.0
            no_churn_probability = 0.0

            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(input_df)[0]
                classes = list(model.classes_)

                for cls, prob in zip(classes, probabilities):
                    label = str(cls).strip().lower()
                    if label in {"yes", "1", "true", "churn"}:
                        churn_probability = float(prob) * 100
                    else:
                        no_churn_probability = float(prob) * 100

            pred_label = str(prediction).strip().lower()
            is_churn = pred_label in {"yes", "1", "true", "churn"} or "churn" == pred_label

            if is_churn:
                st.markdown("""
                <div class="prediction-box churn-box">
                    <div class="prediction-title">🚨 Customer is likely to churn</div>
                    <div>The AI model predicts that this customer may leave the service.</div>
                </div>
                """, unsafe_allow_html=True)
                st.warning("⚠️ This customer has a high risk of leaving. Consider offering retention benefits or personalized support.")
            else:
                st.markdown("""
                <div class="prediction-box safe-box">
                    <div class="prediction-title">🎉 Customer is likely to stay</div>
                    <div>The AI model predicts that this customer is likely to continue using the service.</div>
                </div>
                """, unsafe_allow_html=True)
                st.success("✅ This customer has a lower risk of churn.")

            st.markdown('<div class="section-title">📈 Prediction Probability</div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f'<div class="prob-card"><b>🔴 Probability of Churn</b><div class="prob-value">{churn_probability:.2f}%</div></div>', unsafe_allow_html=True)
                st.progress(min(max(churn_probability / 100, 0.0), 1.0))
            with c2:
                st.markdown(f'<div class="prob-card"><b>🟢 Probability of No Churn</b><div class="prob-value">{no_churn_probability:.2f}%</div></div>', unsafe_allow_html=True)
                st.progress(min(max(no_churn_probability / 100, 0.0), 1.0))

            st.markdown('<div class="section-title">🚦 Customer Risk Level</div>', unsafe_allow_html=True)
            if churn_probability >= 70:
                st.error(f"🔴 HIGH RISK — Churn probability is {churn_probability:.2f}%")
            elif churn_probability >= 40:
                st.warning(f"🟠 MEDIUM RISK — Churn probability is {churn_probability:.2f}%")
            else:
                st.success(f"🟢 LOW RISK — Churn probability is {churn_probability:.2f}%")

            st.markdown('<div class="section-title">📋 Customer Summary</div>', unsafe_allow_html=True)
            s1, s2, s3 = st.columns(3)
            with s1:
                st.metric("Gender", gender)
                st.metric("Tenure", f"{tenure} months")
                st.metric("Contract", contract)
            with s2:
                st.metric("Monthly Charges", f"₹{monthly_rupees:,.2f}")
                st.metric("Total Charges", f"₹{total_rupees:,.2f}")
                st.metric("Internet Service", internet_service)
            with s3:
                st.metric("Payment Method", payment_method)
                st.metric("Phone Service", phone_service)
                st.metric("Paperless Billing", paperless_billing)

            st.markdown('<div class="section-title">💡 Business Recommendation</div>', unsafe_allow_html=True)
            if churn_probability >= 70:
                st.warning("**Recommended actions:**\n\n• Offer a personalized discount\n\n• Provide loyalty benefits\n\n• Contact the customer proactively\n\n• Offer a better contract plan")
            elif churn_probability >= 40:
                st.info("**Recommended actions:**\n\n• Monitor the customer\n\n• Send personalized offers\n\n• Improve customer support\n\n• Encourage longer-term contracts")
            else:
                st.success("**Recommended actions:**\n\n• Continue providing good service\n\n• Consider loyalty rewards\n\n• Encourage continued subscription")

    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")
        st.info("Make sure model/churn_model.pkl is present in the repository and matches the training data.")

st.markdown("""
<div class="footer">
📊 AI Customer Churn Predictor<br>
Built using Python • Machine Learning • Streamlit
</div>
""", unsafe_allow_html=True)
