# Notes – Machine Learning & Deep Learning Reference

## 1. End-to-End ML Workflow
1. Problem framing (metric + baseline)
2. Data ingestion & cleaning (missing values, duplicates, leakage checks)
3. Feature engineering & train/val/test split
4. Training & hyperparameter tuning
5. Evaluation against business & operational thresholds
6. Model packaging, serving & drift monitoring

## 2. Classification Metrics Every SRE/DevOps Engineer Should Know

| Metric | Question Answered | DevOps Analogy |
|---|---|---|
| **Precision** | Of all fired alerts, how many were real incidents? | Low precision = alert fatigue |
| **Recall** | Of all real incidents, how many did we catch? | Low recall = missed outages |
| **F1-Score** | Harmonic mean of precision & recall | Balanced score for imbalanced failures |
| **MAE / RMSE** | How far off is a numeric prediction? | Error in predicted build time (seconds) |

## 3. Data Drift vs Concept Drift
- **Data drift:** Input distribution changes (e.g., new microservice doubles request payload sizes).
- **Concept drift:** Relationship between inputs and outcomes changes (e.g., a timeout that used to indicate failure is now normal due to a heavier job).

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
