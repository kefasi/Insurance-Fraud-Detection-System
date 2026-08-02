# 🛡️ Insurance Fraud Detection System

An end-to-end Machine Learning and Business Intelligence solution for detecting fraudulent insurance claims using **Python, XGBoost, SMOTE, and Power BI**.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-yellow)
![Machine Learning](https://img.shields.io/badge/MachineLearning-XGBoost-green)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-blue)

---

# Project Overview

Insurance fraud is a major challenge for insurance companies worldwide, resulting in billions of dollars in losses each year through staged accidents, inflated repair costs, false claims, and policy abuse.

This project develops a complete fraud detection pipeline capable of:

- Cleaning and preprocessing insurance claims data
- Performing exploratory data analysis (EDA)
- Training multiple machine learning models
- Addressing class imbalance using SMOTE
- Optimizing model performance with hyperparameter tuning
- Building an interactive Power BI dashboard for executives and fraud investigators

The solution combines predictive analytics with business intelligence to support better fraud investigation and decision-making.

---

#  Business Problem

Insurance companies process thousands of claims every day.

Manual fraud investigations are:

- Time-consuming
- Expensive
- Inconsistent
- Unable to investigate every claim

This project aims to build a machine learning solution that automatically identifies high-risk claims, allowing investigators to focus on the most suspicious cases.

---

# Dataset

**Source**

Insurance Claims Dataset (Kaggle)

### Dataset Summary

- **15,420 insurance claims**
- **33 original variables**
- **122 engineered features after preprocessing**

Target Variable

```
FraudFound_P
```

| Value | Meaning |
|--------|----------|
|0|Legitimate Claim|
|1|Fraudulent Claim|

### Class Distribution

|Class|Claims|
|------|------:|
|Legitimate|14,497|
|Fraudulent|923|

Fraud represents only **5.98%** of all claims, making this an imbalanced classification problem.

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- Imbalanced-learn (SMOTE)
- Joblib
- Power BI

---

# Project Structure

```
Insurance-Fraud-Detection-System/

│
├── data/
│   ├── raw/
│   └── processed/
│
├── dashboard/
│   ├── Insurance Fraud Dashboard.pbix
│   
│   ├── dashboard_overview.png
│   ├── customer_policy.png
│   ├── investigation.png
│   └── ml_insights.png
│
├── models/
│
├── notebooks/
│
├── outputs/
│
├── src/
│   ├── preprocess.py
│   ├── eda.py
│   ├── train_logistic.py
│   ├── train_random_forest.py
│   ├── train_xgboost.py
│   ├── train_isolation_forest.py
│   ├── smote.py
│   ├── tune_xgboost.py
│   └── final_model.py
│
├── README.md
├── BUSINESS_REPORT.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

#  Project Workflow

```
Insurance Claims Dataset
            │
            ▼
     Data Cleaning
            │
            ▼
 Feature Engineering
            │
            ▼
Exploratory Data Analysis
            │
            ▼
Machine Learning Models
            │
            ▼
 SMOTE Balancing
            │
            ▼
 Hyperparameter Tuning
            │
            ▼
 Final XGBoost Model
            │
            ▼
 Power BI Dashboard
```

---

#  Exploratory Data Analysis

The project explored several business questions including:

- Fraud by Month
- Fraud by Gender
- Fraud by Marital Status
- Fraud by Vehicle Category
- Fraud by Vehicle Price
- Fraud by Driver Rating
- Fraud by Previous Claims
- Fraud by Police Reports
- Fraud by Witness Presence

### Key Findings

- Utility vehicles recorded the highest fraud percentage.
- Very low-priced and very expensive vehicles had higher fraud rates.
- Claims without witnesses showed slightly higher fraud percentages.
- Claims without police reports had slightly higher fraud percentages.
- Customers with no previous claims showed a higher fraud rate than customers with multiple previous claims.

---

#  Machine Learning Models

Five different machine learning algorithms were trained and evaluated.

| Model | Accuracy | ROC-AUC |
|-------|---------:|---------:|
| Logistic Regression | 93.97% | 0.8137 |
| Random Forest | 93.84% | 0.8350 |
| XGBoost | **94.10%** | **0.8432** |
| Isolation Forest | 89.00% | N/A |
| Final Tuned XGBoost + SMOTE | 93.09% | 0.8403 |

---

#  Final Model Performance

| Metric | Value |
|---------|------:|
| Accuracy | 93.09% |
| Precision | 29% |
| Recall | 11% |
| F1 Score | 16% |
| ROC-AUC | 0.8403 |

### Confusion Matrix

| | Predicted Legitimate | Predicted Fraud |
|---|---:|---:|
| Actual Legitimate | 2851 | 48 |
| Actual Fraud | 165 | 20 |

---

#  Top Fraud Predictors

The final XGBoost model identified the following variables as the strongest fraud indicators:

- Base Policy
- Fault
- Address Change History
- Vehicle Category
- Day Claim Reported
- Policy Type
- Vehicle Make
- Number of Claim Supplements
- Claim Month
- Vehicle Age

These variables help investigators prioritize claims for manual review.

---

#  Power BI Dashboard

The project includes a four-page interactive Power BI dashboard.

---

## Executive Overview

Provides an executive summary of claims, fraud cases, fraud rate, monthly trends, and vehicle analysis.

![Executive Overview](dashboard/page1.png)

---

## Customer & Policy Risk Analysis

Analyzes fraud by customer demographics, policy characteristics, driver ratings, previous claims, and policy types.

![Customer & Policy Risk Analysis](dashboard/page2.png)

---

## Fraud Investigation Dashboard

Provides operational insights for investigators using police reports, witnesses, fault, address changes, supplements, and vehicle age.

![Fraud Investigation Dashboard](dashboard/page3.png)

---

## Machine Learning Insights

Summarizes model performance, feature importance, confusion matrix, and business recommendations.

![Machine Learning Insights](dashboard/page4.png)

---

# 💼 Business Recommendations

- Use machine learning to prioritize claims for investigation rather than replacing investigators.
- Focus investigations on claims with multiple high-risk indicators.
- Retrain the model regularly using new claims data.
- Continue collecting additional fraud-related variables to improve prediction accuracy.
- Combine model predictions with investigator expertise for final claim decisions.

---

# 💡 Skills Demonstrated

This project demonstrates practical experience in:

- Data Cleaning
- Feature Engineering
- Exploratory Data Analysis
- Data Visualization
- Machine Learning
- Class Imbalance Handling (SMOTE)
- Hyperparameter Tuning
- Model Evaluation
- Business Intelligence
- Power BI Dashboard Development
- Business Communication

---

# 🚀 Future Improvements

Potential future enhancements include:

- SHAP Explainable AI
- LightGBM comparison
- CatBoost comparison
- Deep Learning models
- Real-time fraud scoring API
- Streamlit web application
- Azure Machine Learning deployment
- Docker containerization
- CI/CD pipeline

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Insurance-Fraud-Detection-System.git
```

Move into the project

```bash
cd Insurance-Fraud-Detection-System
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run preprocessing

```bash
python src/preprocess.py
```

Train the final model

```bash
python src/final_model.py
```

Open the Power BI dashboard

```
dashboard/Insurance Fraud Dashboard.pbix
```

---

# 👨‍💻 Author

**Kefasi Vurumu**

Aspiring Data Scientist | Data Analyst | Business Intelligence Developer

---

# 📄 License

This project is licensed under the MIT License and is intended for educational and portfolio purposes.