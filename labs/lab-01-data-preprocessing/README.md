# Lab 01: Data Preprocessing Techniques

Hands-on AI/ML preprocessing lab covering missing-value handling, Min-Max feature scaling, and one-hot encoding in **Ubuntu 24.04** with **Python 3.12** (`venv`, avoiding PEP 668 system-wide `pip` conflicts).

## Objectives

- Detect and handle missing numeric and categorical values (`dropna`, `fillna`, `numeric_only=True` for pandas 2.x compatibility).
- Normalize numeric features to `[0, 1]` using `MinMaxScaler`.
- Convert categorical variables into integer indicator columns using `pd.get_dummies(..., dtype=int)`.

## Repository Structure

```text
lab-01-data-preprocessing/
├── README.md
├── requirements.txt
├── src/
│   ├── prep.py
│   └── sample_data.csv
└── screenshots/
