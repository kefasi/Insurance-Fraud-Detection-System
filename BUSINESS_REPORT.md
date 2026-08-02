## Time-Based Analysis

### Fraud Rate by Month

- March recorded the highest fraud rate (7.50%).
- August recorded the second-highest fraud rate (7.45%).
- November recorded the lowest fraud rate (3.83%).

Recommendation:
Claims submitted during March and August should be monitored more closely, as they exhibit relatively higher fraud rates.

## Customer Analysis

### Fraud Rate by Gender

- Male policyholders had a fraud rate of 6.29%.
- Female policyholders had a fraud rate of 4.34%.

Observation:
Gender shows some variation in fraud rates and may contribute to predictive models when combined with other variables.

---

### Fraud Rate by Marital Status

- Widowed policyholders recorded the highest observed fraud rate (8.57%).
- Divorced policyholders recorded the lowest observed fraud rate (3.95%).

Observation:
Further investigation is required to determine whether the high fraud rate among widowed policyholders is influenced by a small sample size.

## Vehicle Analysis

### Fraud Rate by Vehicle Category

| Vehicle Category | Fraud Rate |
|------------------|-----------:|
| Utility | **11.25%** |
| Sedan | **8.22%** |
| Sport | **1.57%** |

### Key Findings

- Utility vehicles recorded the highest fraud rate (11.25%) in the dataset.
- Sedan vehicles recorded the second-highest fraud rate (8.22%).
- Sport vehicles recorded the lowest fraud rate (1.57%).

### Business Insight

Claims involving Utility vehicles should receive additional attention during the fraud investigation process, as they exhibit the highest observed fraud rate. However, vehicle category alone should not determine whether a claim is fraudulent; it should be evaluated alongside other risk factors such as policy details, claim history, police reports, and witness information.

### Recommendation

- Assign a higher initial risk score to Utility vehicle claims.
- Combine vehicle category with other predictive variables in the fraud detection model.
- Monitor future claim trends to determine whether this pattern remains consistent over time.

---

## Vehicle Price Analysis

| Vehicle Price Range | Fraud Rate |
|---------------------|-----------:|
| Less than 20,000 | **9.40%** |
| More than 69,000 | **8.73%** |
| 40,000 – 59,000 | **6.72%** |
| 20,000 – 29,000 | **5.21%** |
| 30,000 – 39,000 | **4.95%** |
| 60,000 – 69,000 | **4.60%** |

### Key Findings

- Vehicles valued at less than 20,000 recorded the highest fraud rate (9.40%).
- Vehicles valued at more than 69,000 recorded the second-highest fraud rate (8.73%).
- Vehicles priced between 60,000 and 69,000 recorded the lowest fraud rate (4.60%).

### Business Insight

The results suggest that fraud is more prevalent at both the lower and higher ends of the vehicle price spectrum. This may indicate different fraud patterns across market segments. Lower-value vehicles may be associated with different claim behaviors, while higher-value vehicles may involve larger financial incentives. These observations should be investigated further before drawing causal conclusions.

### Recommendation

- Apply additional fraud screening to claims involving very low-value and very high-value vehicles.
- Combine vehicle price with variables such as deductible, vehicle age, police reports, and previous claims to improve fraud detection accuracy.
- Continue monitoring fraud trends across vehicle price categories to validate whether these patterns persist over time.

## Investigation Analysis

### Fraud Rate by Police Report

| Police Report Filed | Fraud Rate |
|----------------------|-----------:|
| No | **6.05%** |
| Yes | **3.74%** |

### Key Findings

- Claims without a police report recorded a fraud rate of **6.05%**.
- Claims with a police report recorded a fraud rate of **3.74%**.

### Business Insight

Claims submitted without an official police report were associated with a higher observed fraud rate. While the absence of a police report does not indicate fraud on its own, it may increase the level of risk associated with a claim.

### Recommendation

- Assign additional review priority to claims submitted without a police report.
- Combine police report status with other fraud indicators such as witness presence, vehicle category, claim history, and policy details before making investigation decisions.

---

## Fraud Rate by Witness Presence

| Witness Present | Fraud Rate |
|-----------------|-----------:|
| No | **6.00%** |
| Yes | **3.45%** |

### Key Findings

- Claims without witnesses recorded a fraud rate of **6.00%**.
- Claims with witnesses recorded a fraud rate of **3.45%**.

### Business Insight

Claims without independent witnesses were more likely to be fraudulent than claims supported by witnesses. Independent witnesses may provide additional evidence that reduces uncertainty during the investigation process.

### Recommendation

- Prioritize claims without witnesses for further investigation.
- Consider witness availability as one component of the overall fraud risk score rather than a standalone decision factor.

---

## Fraud Rate by Previous Claims

| Previous Claims | Fraud Rate |
|-----------------|-----------:|
| None | **7.79%** |
| 1 | **6.21%** |
| 2–4 | **5.36%** |
| More than 4 | **3.38%** |

### Key Findings

- Customers with no previous claims recorded the highest fraud rate (7.79%).
- Customers with more than four previous claims recorded the lowest fraud rate (3.38%).

### Business Insight

Contrary to common assumptions, customers with multiple previous claims did not exhibit the highest fraud rate in this dataset. Instead, first-time claimants or customers with no prior claims were associated with a higher observed fraud rate.

This finding highlights the importance of relying on data rather than assumptions when developing fraud detection strategies.

### Recommendation

- Avoid assuming that customers with many historical claims present the greatest fraud risk.
- Allow the machine learning model to determine the importance of previous claims alongside other variables.
- Investigate whether first-time claimants exhibit other characteristics associated with fraudulent behavior.

# Feature Importance Analysis

## Top Predictive Features

A Random Forest classifier was trained to estimate the relative importance of each feature in predicting fraudulent insurance claims.

### Top Features

| Rank | Feature | Importance |
|------:|----------------------------|-----------:|
| 1 | Age | 0.0732 |
| 2 | Week of Month | 0.0406 |
| 3 | Week of Month Claimed | 0.0405 |
| 4 | Driver Rating | 0.0386 |
| 5 | Third Party Fault | 0.0332 |

### Key Findings

- Customer age was identified as the most influential predictor of fraudulent claims.
- Claim timing (week of occurrence and week of reporting) contributed significantly to fraud prediction.
- Driver rating and fault assignment were also among the strongest predictors.
- Previous claim history remained an important feature, supporting observations made during exploratory analysis.

### Business Insight

The feature importance analysis confirms that fraud detection should rely on multiple variables rather than a single characteristic. Demographic information, claim timing, policy details, and claim history all contribute to predicting fraudulent behavior.

### Recommendation

Develop fraud detection models using a combination of customer demographics, vehicle information, claim history, accident timing, and policy attributes to maximize predictive performance.

# Power BI Dashboard Interpretation

## Page 1 – Executive Overview

The Executive Overview provides a high-level summary of insurance claims and fraud activity.

### Key KPIs

- Total Claims
- Fraud Cases
- Fraud Rate
- Model Accuracy
- ROC-AUC Score

These KPIs allow management to monitor the overall fraud situation without examining individual claims.

### Monthly Fraud Trend

The monthly analysis shows that fraud is present throughout the year, with slight increases during specific months. While the variation is relatively small, these seasonal differences may help insurers allocate investigation resources more effectively.

### Vehicle Category Analysis

Utility vehicles recorded the highest fraud percentage among all vehicle categories.

This suggests that investigators should pay closer attention to claims involving utility vehicles, particularly when combined with other high-risk indicators.

### Vehicle Price Analysis

Claims involving:

- very low-value vehicles
- very high-value vehicles

experienced higher fraud percentages than mid-range vehicles.

This may indicate different fraud motivations:

- inflating repair costs for low-value vehicles
- maximizing insurance payouts on expensive vehicles

---

## Page 2 – Customer & Policy Risk Analysis

This page focuses on identifying customer profiles associated with elevated fraud risk.

### Gender

Male policyholders recorded a slightly higher fraud rate than female policyholders.

The difference is relatively small and should not be interpreted as a causal relationship.

### Marital Status

Widowed policyholders showed the highest fraud percentage.

However, this category contains relatively few observations and should therefore be interpreted with caution.

### Previous Claims

Customers with no previous claims displayed a higher fraud percentage than customers with multiple historical claims.

One possible explanation is that first-time claimants may include opportunistic fraud cases, while long-term customers tend to have more established insurance histories.

### Driver Rating

Driver ratings showed moderate differences in fraud occurrence, suggesting that driving history alone is not a strong predictor but contributes when combined with other variables.

---

## Page 3 – Fraud Investigation Dashboard

This dashboard is designed for operational fraud investigators.

### Police Reports

Claims without police reports showed slightly higher fraud rates than claims supported by official police documentation.

Missing documentation may therefore increase the need for further investigation.

### Witness Presence

Claims without witnesses experienced higher fraud percentages.

Independent witnesses provide additional evidence that may reduce fraudulent behaviour.

### Fault Analysis

Fault allocation was identified as one of the strongest predictors in the XGBoost model.

Claims involving third-party fault were among the most influential variables used during fraud prediction.

### Address Change History

Frequent address changes appeared among the most important variables identified by the final model.

Repeated address changes may indicate elevated fraud risk and should be considered alongside other indicators.

---

## Page 4 – Machine Learning Insights

The final page summarizes model performance and explains the machine learning results.

### Model Comparison

Five algorithms were evaluated.

The final tuned XGBoost model delivered the strongest overall balance between predictive performance and fraud detection capability.

### Feature Importance

The most influential variables included:

- Base Policy
- Fault
- Address Change History
- Vehicle Category
- Policy Type
- Vehicle Make
- Number of Supplements

These variables contributed most strongly to fraud prediction.

### Confusion Matrix

The confusion matrix demonstrates that the model correctly classified most legitimate claims while identifying a portion of fraudulent claims.

Although fraud recall remains relatively low, the model significantly reduces the number of claims requiring manual investigation.

---

# Key Business Findings

The project identified several important fraud patterns.

- Utility vehicles exhibited the highest fraud percentage.
- Low-value and high-value vehicles were associated with elevated fraud rates.
- Claims without witnesses showed higher fraud percentages.
- Claims lacking police reports displayed slightly higher fraud occurrence.
- Address change history emerged as an important fraud indicator.
- Policy type and fault allocation were among the strongest machine learning predictors.

---

# Business Recommendations

Based on the analysis, the following recommendations are proposed:

### Recommendation 1

Use the machine learning model as a fraud screening tool rather than a replacement for investigators.

---

### Recommendation 2

Prioritize investigations for claims containing multiple high-risk indicators such as:

- Utility vehicles
- No witnesses
- No police report
- Multiple address changes
- High-risk policy types

---

### Recommendation 3

Continue collecting additional claim information such as repair estimates, accident photographs, claim processing times, and geospatial data to improve future model performance.

---

### Recommendation 4

Retrain the machine learning model regularly as new claims become available to ensure prediction accuracy remains high.

---

### Recommendation 5

Combine model predictions with investigator expertise to improve operational decision-making while minimizing false accusations.

---

# Project Limitations

Several limitations should be considered.

- Fraud cases represented only approximately 6% of the dataset.
- The model achieved relatively low fraud recall despite SMOTE balancing.
- Additional behavioural and financial variables would likely improve performance.
- The dataset represents historical claims and may not capture emerging fraud patterns.

---

# Conclusion

This project successfully demonstrated the application of machine learning and business intelligence to insurance fraud detection.

By combining Python, XGBoost, SMOTE, and Power BI, the solution provides insurance companies with a practical tool for identifying suspicious claims, improving investigation efficiency, and supporting evidence-based decision-making.

Although further improvements are possible, the project establishes a strong foundation for future fraud analytics systems and demonstrates the value of predictive analytics in the insurance industry.