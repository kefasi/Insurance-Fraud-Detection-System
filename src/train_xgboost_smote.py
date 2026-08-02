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

# ============================================================
# PROJECT TITLE
# ============================================================

print("=" * 60)
print("XGBOOST + SMOTE")
print("=" * 60)

# ============================================================
# LOAD DATA
# ============================================================

train = pd.read_csv("./data/processed/train.csv")
test = pd.read_csv("./data/processed/test.csv")

# Split features and target
X_train = train.drop("FraudFound_P", axis=1)
y_train = train["FraudFound_P"]

X_test = test.drop("FraudFound_P", axis=1)
y_test = test["FraudFound_P"]

# ============================================================
# APPLY SMOTE
# ============================================================

print("\nApplying SMOTE...")

smote = SMOTE(random_state=42)

X_train_smote, y_train_smote = smote.fit_resample(
    X_train,
    y_train
)

# Display class balance before and after SMOTE
print("\nBefore SMOTE")
print(y_train.value_counts())

print("\nAfter SMOTE")
print(y_train_smote.value_counts())

# ============================================================
# TRAIN XGBOOST
# ============================================================

print("\nTraining XGBoost on SMOTE Data...")

model = XGBClassifier(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=5,
    random_state=42,
    eval_metric="logloss"
)

model.fit(
    X_train_smote,
    y_train_smote
)

# ============================================================
# MAKE PREDICTIONS
# ============================================================

print("\nMaking Predictions...")

y_pred = model.predict(X_test)

y_prob = model.predict_proba(X_test)[:, 1]

# ============================================================
# MODEL EVALUATION
# ============================================================

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

accuracy = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {accuracy:.4f}")

print("\nClassification Report")
print(classification_report(y_test, y_pred))

roc = roc_auc_score(y_test, y_prob)
print(f"\nROC-AUC Score: {roc:.4f}")

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix")
print(cm)

# ============================================================
# CONFUSION MATRIX PLOT
# ============================================================

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Legitimate", "Fraud"]
)

disp.plot(cmap="Greens")

plt.title("XGBoost + SMOTE Confusion Matrix")

plt.show()

# ============================================================
# FEATURE IMPORTANCE
# ============================================================

feature_importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 15 Most Important Features")
print(feature_importance.head(15))

plt.figure(figsize=(10, 8))

plt.barh(
    feature_importance.head(15)["Feature"],
    feature_importance.head(15)["Importance"]
)

plt.gca().invert_yaxis()

plt.title("Top 15 Feature Importances (XGBoost + SMOTE)")
plt.xlabel("Importance")

plt.tight_layout()
plt.show()

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("TRAINING COMPLETE")
print("=" * 60)
print("XGBoost with SMOTE has finished successfully.")