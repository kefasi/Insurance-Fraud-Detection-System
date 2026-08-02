import pandas as pd

from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier

from sklearn.model_selection import GridSearchCV

# ============================================================
# PROJECT TITLE
# ============================================================

print("=" * 60)
print("XGBOOST HYPERPARAMETER TUNING")
print("=" * 60)

# ============================================================
# LOAD DATA
# ============================================================

print("\nLoading processed training data...")

train = pd.read_csv("./data/processed/train.csv")

X_train = train.drop("FraudFound_P", axis=1)
y_train = train["FraudFound_P"]

print(f"Training samples: {len(X_train)}")
print(f"Number of features: {X_train.shape[1]}")

# ============================================================
# APPLY SMOTE
# ============================================================

print("\nApplying SMOTE...")

smote = SMOTE(random_state=42)

X_train_smote, y_train_smote = smote.fit_resample(
    X_train,
    y_train
)

print("\nClass distribution after SMOTE:")
print(y_train_smote.value_counts())

# ============================================================
# CREATE BASE MODEL
# ============================================================

model = XGBClassifier(
    random_state=42,
    eval_metric="logloss",
    use_label_encoder=False
)

# ============================================================
# PARAMETER GRID
# ============================================================

param_grid = {

    "n_estimators": [100, 200, 300],

    "learning_rate": [0.01, 0.05, 0.1],

    "max_depth": [3, 5, 7]

}

print("\nParameter combinations to test:")
print(
    len(param_grid["n_estimators"])
    * len(param_grid["learning_rate"])
    * len(param_grid["max_depth"])
)

# ============================================================
# GRID SEARCH
# ============================================================

grid = GridSearchCV(

    estimator=model,

    param_grid=param_grid,

    scoring="f1",

    cv=5,

    verbose=2,

    n_jobs=-1

)

# ============================================================
# TRAIN GRID SEARCH
# ============================================================

print("\nSearching for the best parameters...\n")

grid.fit(
    X_train_smote,
    y_train_smote
)

# ============================================================
# RESULTS
# ============================================================

print("\n" + "=" * 60)
print("GRID SEARCH COMPLETE")
print("=" * 60)

print("\nBest Parameters")
print("----------------")
print(grid.best_params_)

print("\nBest Cross-Validation F1 Score")
print("------------------------------")
print(f"{grid.best_score_:.4f}")

# ============================================================
# BEST MODEL
# ============================================================

best_model = grid.best_estimator_

print("\nBest Model")
print("----------")
print(best_model)

print("\nHyperparameter tuning completed successfully.")