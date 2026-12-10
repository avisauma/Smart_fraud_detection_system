from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data/transactions.csv"
MODEL_DIR=ROOT/"models"
DB=ROOT/"smart_fraud.db"
POLICY_DIR=ROOT/"policies"
