import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
    ConfusionMatrixDisplay
)

print("=" * 60)
print("FINAL INSURANCE FRAUD DETECTION MODEL")
print("=" * 60)

# ============================================================
# LOAD DATA
# ============================================================

train = pd.read_csv("./data/processed/train.csv")
test = pd.read_csv("./data/processed/test.csv")

X_train = train.drop("FraudFound_P", axis=1)
y_train = train["FraudFound_P"]

X_test = test.drop("FraudFound_P", axis=1)
y_test = test["FraudFound_P"]

print(f"\nTraining samples: {len(X_train)}")
print(f"Testing samples : {len(X_test)}")

# ============================================================
# APPLY SMOTE
# ============================================================

print("\nApplying SMOTE...")

smote = SMOTE(random_state=42)

X_train_smote, y_train_smote = smote.fit_resample(
    X_train,
    y_train
)

print("\nClass distribution after SMOTE")
print(y_train_smote.value_counts())

# ============================================================
# FINAL XGBOOST MODEL
# ============================================================

print("\nTraining Final XGBoost Model...")

model = XGBClassifier(
    learning_rate=0.05,
    max_depth=7,
    n_estimators=300,
    random_state=42,
    eval_metric="logloss"
)

model.fit(
    X_train_smote,
    y_train_smote
)

# ============================================================
# PREDICTIONS
# ============================================================

print("\nMaking Predictions...")

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

# ============================================================
# EVALUATION
# ============================================================

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

accuracy = accuracy_score(y_test, y_pred)
roc = roc_auc_score(y_test, y_prob)

print(f"\nAccuracy : {accuracy:.4f}")
print(f"ROC-AUC  : {roc:.4f}")

print("\nClassification Report")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix")
print(cm)

# ============================================================
# SAVE MODEL
# ============================================================

os.makedirs("./models", exist_ok=True)

joblib.dump(
    model,
    "./models/final_xgboost_model.pkl"
)

print("\nModel saved successfully!")

# ============================================================
# FEATURE IMPORTANCE
# ============================================================

importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 20 Features")
print(importance.head(20))

os.makedirs("./outputs", exist_ok=True)

importance.head(20).to_csv(
    "./outputs/feature_importance.csv",
    index=False
)

# ============================================================
# FEATURE IMPORTANCE CHART
# ============================================================

plt.figure(figsize=(10,8))

plt.barh(
    importance.head(20)["Feature"],
    importance.head(20)["Importance"]
)

plt.gca().invert_yaxis()

plt.title("Top 20 Feature Importance")
plt.xlabel("Importance")

plt.tight_layout()

plt.savefig(
    "./outputs/feature_importance.png",
    dpi=300
)

plt.show()

# ============================================================
# CONFUSION MATRIX
# ============================================================

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Legitimate", "Fraud"]
)

disp.plot(cmap="Greens")

plt.title("Final Confusion Matrix")

plt.savefig(
    "./outputs/confusion_matrix.png",
    dpi=300
)

plt.show()

print("\nConfusion matrix saved.")

print("\nProject completed successfully!")