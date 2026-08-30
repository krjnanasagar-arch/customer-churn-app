from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
import os


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="AI Customer Churn Prediction API",
    description="API for predicting customer churn",
    version="1.0.0"
)


# ============================================================
# MODEL PATH
# ============================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "churn_model.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

try:
    model = joblib.load(MODEL_PATH)

    print("Churn model loaded successfully!")
    print("Model path:", MODEL_PATH)

except Exception as e:
    print("ERROR: Could not load churn model.")
    print("Model path:", MODEL_PATH)
    print("Error:", e)
    model = None


# ============================================================
# INPUT DATA MODEL
# ============================================================

class CustomerData(BaseModel):

    gender: str
    senior_citizen: int

    partner: str
    dependents: str

    tenure: int

    phone_service: str
    multiple_lines: str

    internet_service: str
    online_security: str
    online_backup: str
    device_protection: str
    tech_support: str
    streaming_tv: str
    streaming_movies: str

    contract: str
    paperless_billing: str

    payment_method: str

    monthly_charges: float
    total_charges: float


# ============================================================
# HEALTH ENDPOINT
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


# ============================================================
# PREDICTION ENDPOINT
# ============================================================

@app.post("/predict")
def predict_churn(customer: CustomerData):

    if model is None:
        raise HTTPException(
            status_code=500,
            detail="Churn model is not loaded."
        )

    try:

        # ----------------------------------------------------
        # Convert API input to DataFrame
        # ----------------------------------------------------

        customer_data = pd.DataFrame([{

            "gender": customer.gender,

            "SeniorCitizen": customer.senior_citizen,

            "Partner": customer.partner,

            "Dependents": customer.dependents,

            "tenure": customer.tenure,

            "PhoneService": customer.phone_service,

            "MultipleLines": customer.multiple_lines,

            "InternetService": customer.internet_service,

            "OnlineSecurity": customer.online_security,

            "OnlineBackup": customer.online_backup,

            "DeviceProtection": customer.device_protection,

            "TechSupport": customer.tech_support,

            "StreamingTV": customer.streaming_tv,

            "StreamingMovies": customer.streaming_movies,

            "Contract": customer.contract,

            "PaperlessBilling": customer.paperless_billing,

            "PaymentMethod": customer.payment_method,

            "MonthlyCharges": customer.monthly_charges,

            "TotalCharges": customer.total_charges

        }])


        # ----------------------------------------------------
        # Prediction
        # ----------------------------------------------------

        prediction = model.predict(customer_data)[0]

        prediction_value = int(prediction)


        # ----------------------------------------------------
        # Prediction probability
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

            if prediction_value == 1:

                churn_probability = 1.0
                no_churn_probability = 0.0

            else:

                churn_probability = 0.0
                no_churn_probability = 1.0


        # ----------------------------------------------------
        # Return result
        # ----------------------------------------------------

        return {

            "prediction": prediction_value,

            "prediction_label":
                "High Risk - Customer Likely to Churn"
                if prediction_value == 1
                else
                "Low Risk - Customer Likely to Stay",

            "churn_probability":
                round(churn_probability, 4),

            "churn_probability_percentage":
                round(churn_probability * 100, 2),

            "no_churn_probability":
                round(no_churn_probability, 4),

            "no_churn_probability_percentage":
                round(no_churn_probability * 100, 2)

        }


    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )


# ============================================================
# ROOT ENDPOINT
# ============================================================

@app.get("/")
def root():

    return {

        "message": "AI Customer Churn Prediction API",

        "status": "running",

        "endpoints": {

            "health": "/health",

            "prediction": "/predict"

        }

    }