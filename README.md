
# Smart Fraud Detection System

## Project Overview
Smart Fraud Detection System is a machine learning-based application designed to identify potentially fraudulent transactions and analyze transaction risk.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- FastAPI
- Streamlit
- SQL
- Power BI

## Features
- Fraud transaction detection
- Machine learning predictions
- Transaction analysis
- Risk analysis
- Interactive dashboard
- API integration

## Installation and Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` in your browser.

## Project Structure
- `app/` – Application and API files
- `data/` – Transaction datasets
- `models/` – Trained ML models
- `policies/` – Fraud policies
- `power_bi/` – Power BI dashboard resources
- `sql/` – Database schema
- `dashboard.py` – Dashboard application
- `train_model.py` – Model training

## Author
Avisha Uma