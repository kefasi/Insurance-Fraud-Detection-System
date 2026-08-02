import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)

print("=" * 60)
print("ISOLATION FOREST")
print("=" * 60)

train = pd.read_csv("./data/processed/train.csv")
test = pd.read_csv("./data/processed/test.csv")

X_train = train.drop("FraudFound_P", axis=1)
y_train = train["FraudFound_P"]

X_test = test.drop("FraudFound_P", axis=1)
y_test = test["FraudFound_P"]

print("\nTraining Isolation Forest...")

model = IsolationForest(
    n_estimators=200,
    contamination=0.06,
    random_state=42
)
model.fit(X_train)

print("Detecting anomalies...")

# Isolation Forest predictions
y_pred = model.predict(X_test)

# Convert Isolation Forest output
y_pred = [1 if x == -1 else 0 for x in y_pred]

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print("\nClassification Report")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix")
print(cm)

print("\nNumber of suspicious claims detected:")

print(sum(y_pred))