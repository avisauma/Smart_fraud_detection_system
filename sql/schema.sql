CREATE TABLE customers(customer_id VARCHAR(20) PRIMARY KEY, created_at TIMESTAMP, risk_profile VARCHAR(30));
CREATE TABLE transactions(transaction_id VARCHAR(20) PRIMARY KEY, customer_id VARCHAR(20), amount DECIMAL(12,2), merchant VARCHAR(100), timestamp TIMESTAMP, device_id VARCHAR(30), location VARCHAR(100));
CREATE TABLE predictions(transaction_id VARCHAR(20), model_version VARCHAR(30), probability DECIMAL(7,6), risk_band VARCHAR(10), created_at TIMESTAMP);
CREATE TABLE feature_explanations(transaction_id VARCHAR(20), feature VARCHAR(100), contribution DECIMAL(10,6), rank INTEGER);
CREATE TABLE investigations(investigation_id INTEGER PRIMARY KEY, transaction_id VARCHAR(20), summary TEXT, evidence TEXT, status VARCHAR(30), analyst VARCHAR(100));
CREATE TABLE actions(action_id INTEGER PRIMARY KEY, investigation_id INTEGER, action_type VARCHAR(50), approval_status VARCHAR(30), executed_at TIMESTAMP);
CREATE TABLE audit_log(id INTEGER PRIMARY KEY, event VARCHAR(100), details TEXT, created_at TIMESTAMP);
