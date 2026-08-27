import pandas as pd

# Load the dataset
data_path = "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
df = pd.read_csv(data_path)

print("Original dataset shape:", df.shape)

# Convert TotalCharges to numeric
# Blank/invalid values become NaN
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Display missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Remove rows with missing TotalCharges
df = df.dropna(subset=["TotalCharges"])

# Remove customerID because it is only an identifier
df = df.drop("customerID", axis=1)

# Convert Churn from Yes/No to 1/0
df["Churn"] = df["Churn"].map({
    "Yes": 1,
    "No": 0
})

print("\nDataset shape after cleaning:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nChurn distribution:")
print(df["Churn"].value_counts())

print("\nFirst 5 rows of cleaned data:")
print(df.head())
# Save cleaned dataset
output_path = "data/cleaned_churn.csv"
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved to:", output_path)