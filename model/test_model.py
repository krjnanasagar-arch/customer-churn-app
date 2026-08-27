import pandas as pd
import joblib


# ----------------------------------------
# 1. Load the saved model
# ----------------------------------------

model_path = "model/churn_model.pkl"

model = joblib.load(model_path)

print("Model loaded successfully!")


# ----------------------------------------
# 2. Load the cleaned dataset
# ----------------------------------------

data_path = "data/cleaned_churn.csv"

df = pd.read_csv(data_path)

print("Dataset loaded successfully!")


# ----------------------------------------
# 3. Select one customer for testing
# ----------------------------------------

customer = df.drop("Churn", axis=1).iloc[[0]]


print("\nCustomer data used for prediction:")
print(customer.to_string(index=False))


# ----------------------------------------
# 4. Make prediction
# ----------------------------------------

prediction = model.predict(customer)[0]

probability = model.predict_proba(customer)[0]


# ----------------------------------------
# 5. Display result
# ----------------------------------------

print("\n====================================")
print("CHURN PREDICTION")
print("====================================")

if prediction == 1:
    print("Prediction: CUSTOMER WILL CHURN")
else:
    print("Prediction: CUSTOMER WILL NOT CHURN")

print(f"Probability of No Churn: {probability[0] * 100:.2f}%")
print(f"Probability of Churn: {probability[1] * 100:.2f}%")

print("====================================")