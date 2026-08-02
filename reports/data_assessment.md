# Logistic Regression Results

## Model Performance

| Metric | Value |
|---------|-------|
| Accuracy | **93.97%** |
| Precision (Fraud) | **33%** |
| Recall (Fraud) | **1%** |
| F1-Score (Fraud) | **1%** |
| ROC-AUC | **0.814** |

## Key Findings

Although the model achieved a high overall accuracy of **93.97%**, it detected only **1 out of 185 fraudulent claims**. This resulted in a fraud recall of just **1%**, making the model unsuitable for practical fraud detection despite its high accuracy.

The high ROC-AUC score (**0.814**) indicates that the model learned useful patterns from the data. However, the default classification threshold favored predicting legitimate claims due to the strong class imbalance in the dataset.

## Business Recommendation

Logistic Regression should be used as a baseline model only. More advanced algorithms, such as Random Forest and XGBoost, are expected to perform better because they can capture complex relationships and are generally more robust when dealing with imbalanced datasets.

## Random Forest Results

| Metric | Value |
|---------|-------|
| Accuracy | **93.84%** |
| Precision (Fraud) | **38%** |
| Recall (Fraud) | **4%** |
| F1-Score (Fraud) | **8%** |
| ROC-AUC | **0.835** |

### Key Findings

Random Forest slightly reduced overall accuracy compared to Logistic Regression, but substantially improved fraud detection performance.

The model identified **8 fraudulent claims**, compared to only **1** detected by Logistic Regression. Fraud recall increased from **1% to 4%**, while precision also improved from **33% to 38%**.

Although performance remains limited due to the highly imbalanced dataset, Random Forest demonstrated a stronger ability to identify complex fraud patterns and provided a higher ROC-AUC score.

### Business Recommendation

Random Forest represents a stronger baseline model for fraud detection than Logistic Regression. Future improvements should focus on handling class imbalance through techniques such as SMOTE, hyperparameter tuning, or gradient boosting methods like XGBoost.