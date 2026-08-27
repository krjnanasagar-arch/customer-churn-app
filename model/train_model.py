import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# --------------------------------------------------
# 1. Load cleaned dataset
# --------------------------------------------------

data_path = "data/cleaned_churn.csv"

df = pd.read_csv(data_path)

print("Cleaned dataset loaded successfully!")
print("Dataset shape:", df.shape)


# --------------------------------------------------
# 2. Separate features (X) and target (y)
# --------------------------------------------------

X = df.drop("Churn", axis=1)
y = df["Churn"]

print("\nFeatures:")
print(X.columns.tolist())

print("\nTarget:")
print("Churn")


# --------------------------------------------------
# 3. Identify categorical and numerical columns
# --------------------------------------------------

categorical_columns = X.select_dtypes(
    include=["object"]
).columns.tolist()

numerical_columns = X.select_dtypes(
    exclude=["object"]
).columns.tolist()

print("\nCategorical columns:")
print(categorical_columns)

print("\nNumerical columns:")
print(numerical_columns)


# --------------------------------------------------
# 4. Create preprocessing pipeline
# --------------------------------------------------

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_columns
        ),
       (
        "numerical",
        StandardScaler(),
        numerical_columns
       )
    ]
)


# --------------------------------------------------
# 5. Create machine learning model
# --------------------------------------------------

model = LogisticRegression(
    max_iter=2000,
    class_weight="balanced"
)


# --------------------------------------------------
# 6. Combine preprocessing + model
# --------------------------------------------------

pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("model", model)
    ]
)


# --------------------------------------------------
# 7. Split data into training and testing sets
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# --------------------------------------------------
# 8. Train the model
# --------------------------------------------------

print("\nTraining model...")

pipeline.fit(X_train, y_train)

print("Model training completed!")


# --------------------------------------------------
# 9. Make predictions
# --------------------------------------------------

y_pred = pipeline.predict(X_test)


# --------------------------------------------------
# 10. Evaluate model
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\n====================================")
print("MODEL PERFORMANCE")
print("====================================")

print(f"\nAccuracy: {accuracy:.4f}")
print(f"Accuracy percentage: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))


# --------------------------------------------------
# 11. Save complete pipeline
# --------------------------------------------------

model_path = "model/churn_model.pkl"

joblib.dump(pipeline, model_path)

print("\n====================================")
print("MODEL SAVED SUCCESSFULLY!")
print("====================================")
print("Saved model:", model_path)