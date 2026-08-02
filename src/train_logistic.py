import pandas as pd

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
    ConfusionMatrixDisplay
)

from sklearn.model_selection import train_test_split

import matplotlib.pyplot as plt

print("=" * 60)
print("LOGISTIC REGRESSION MODEL")
print("=" * 60)

train = pd.read_csv("./data/processed/train.csv")
test = pd.read_csv("./data/processed/test.csv")

X_train = train.drop("FraudFound_P", axis=1)
y_train = train["FraudFound_P"]

X_test = test.drop("FraudFound_P", axis=1)
y_test = test["FraudFound_P"]

print("\nTraining Logistic Regression Model...")

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(X_train, y_train)

print("Model trained successfully!")

print("Making Predictions...")

y_pred = model.predict(X_test)

y_prob = model.predict_proba(X_test)[:, 1]

print("\nModel Performance")
print("=" * 60)

accuracy = accuracy_score(y_test, y_pred)

print(f"Accuracy: {accuracy:.4f}")

print("\nClassification Report")
print(classification_report(y_test, y_pred))

print("\nROC-AUC Score")
print(roc_auc_score(y_test, y_prob))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, y_pred))