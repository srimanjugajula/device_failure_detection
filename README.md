# Device Failure Detection Project

This project detects anomalies in device temperature time-series data.

## Structure
- `data/`: Contains the dataset.
- `notebooks/`: Modular analysis notebooks.
- `src/`: Reusable Python scripts.
  - `data_loader.py`: Loading CSV data.
  - `preprocessor.py`: Cleaning and time-series feature engineering.
  - `models.py`: Anomaly detection using Isolation Forest and Elliptic Envelope.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Run analysis from `notebooks/`.
