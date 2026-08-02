print("Preprocess script started")
import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("./data/raw/insurance_claims.csv")

print("=" * 50)
print("ORIGINAL DATASET")
print("=" * 50)
print(df.shape)

# Drop ID columns
df = df.drop(columns=["PolicyNumber", "RepNumber"])

# Separate target
X = df.drop("FraudFound_P", axis=1)
y = df["FraudFound_P"]

# Identify feature types
categorical_cols = X.select_dtypes(include="object").columns

# One-hot encode categorical features
X = pd.get_dummies(
    X,
    columns=categorical_cols,
    drop_first=True
)

print("\nProcessed feature matrix:")
print(X.shape)

# Train-test split (preserve fraud ratio)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining set:")
print(X_train.shape)

print("\nTesting set:")
print(X_test.shape)

print("\nFraud distribution:")
print(y_train.value_counts(normalize=True))

# Save processed data
train = X_train.copy()
train["FraudFound_P"] = y_train

test = X_test.copy()
test["FraudFound_P"] = y_test

train.to_csv("./data/processed/train.csv", index=False)
test.to_csv("./data/processed/test.csv", index=False)

print("\nProcessed files saved successfully.")