import sqlite3
from .config import DB
def connect(): return sqlite3.connect(DB)
def init_db():
    with connect() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS predictions(transaction_id TEXT, model_version TEXT, probability REAL, risk_band TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS investigations(investigation_id INTEGER PRIMARY KEY AUTOINCREMENT, transaction_id TEXT, summary TEXT, evidence TEXT, status TEXT, analyst TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS actions(action_id INTEGER PRIMARY KEY AUTOINCREMENT, investigation_id INTEGER, action_type TEXT, approval_status TEXT, executed_at TEXT);
        CREATE TABLE IF NOT EXISTS audit_log(id INTEGER PRIMARY KEY AUTOINCREMENT, event TEXT, details TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        """)
def audit(event,details):
    with connect() as c: c.execute('INSERT INTO audit_log(event,details) VALUES(?,?)',(event,str(details)))
