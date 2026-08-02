import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
    ConfusionMatrixDisplay
)

print("=" * 60)
print("RANDOM FOREST MODEL")
print("=" * 60)

train = pd.read_csv("./data/processed/train.csv")
test = pd.read_csv("./data/processed/test.csv")

X_train = train.drop("FraudFound_P", axis=1)
y_train = train["FraudFound_P"]

X_test = test.drop("FraudFound_P", axis=1)
y_test = test["FraudFound_P"]

print("\nTraining Random Forest...")

rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

rf.fit(X_train, y_train)
print("Making Predictions...")

y_pred = rf.predict(X_test)

y_prob = rf.predict_proba(X_test)[:, 1]

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {accuracy:.4f}")

# Classification Report
print("\nClassification Report")
print(classification_report(y_test, y_pred))

# ROC-AUC
roc = roc_auc_score(y_test, y_prob)
print(f"\nROC-AUC Score: {roc:.4f}")

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix")
print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Legitimate", "Fraud"]
)

disp.plot(cmap="Blues")

plt.title("Random Forest Confusion Matrix")

plt.show()