# Smart Fraud Detection System – Complete Project Starter

This is the supplied FinGuard AI PRD project with its **name changed only** to Smart Fraud Detection System. The original PDF is included as `FinGuard_AI_Detailed_PRD_reference.pdf`.

## Setup (Windows / VS Code)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## APIs
- `GET /health`
- `GET /transactions`
- `GET /transactions/{id}`
- `GET /transactions/{id}/risk`
- `POST /predict`
- `POST /investigations`
- `POST /agent/chat`
- `POST /actions/{id}/approve` (requires an existing action record; demo record can be created with `python -m app.create_demo_action`)

## Train models again
Run `python train_model.py` only if you want to retrain. The pre-trained demo models are included.

## Power BI
Import `power_bi/fraud_dashboard_data.csv`; follow `power_bi/POWER_BI_GUIDE.md`.

## Dataset
`data/transactions.csv` contains 2,400 synthetic records. No real customer/bank information is used.

## Academic integrity / scope
Read `PROJECT_OVERVIEW.md` for implemented vs extension features. This is a demo, not a production banking system. Model scores are risk indicators, not proof of fraud; sensitive actions require authorized human approval.
