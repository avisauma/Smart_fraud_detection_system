# Power BI Dashboard
Import `fraud_dashboard_data.csv` with Get Data > Text/CSV.

## KPI cards
- Total Transactions = COUNT(transaction_id)
- Fraud Transactions = SUM(is_fraud)
- Fraud Rate = Fraud Transactions / Total Transactions
- Average Fraud Probability = AVERAGE(fraud_probability)

## Visuals
- Donut: risk_band by transaction count
- Column: merchant_category by transaction count
- Line: transaction_timestamp by average fraud_probability
- Bar: merchant_category by fraud count
- Table: transaction_id, amount, merchant_category, fraud_probability, risk_band

## Slicers
risk_band, merchant_category, payment_type, transaction_hour, new_device, location_change.

## DAX
```DAX
Total Transactions = COUNTROWS('fraud_dashboard_data')
Fraud Transactions = CALCULATE(COUNTROWS('fraud_dashboard_data'), 'fraud_dashboard_data'[is_fraud] = 1)
Fraud Rate = DIVIDE([Fraud Transactions], [Total Transactions], 0)
Average Fraud Probability = AVERAGE('fraud_dashboard_data'[fraud_probability])
```
