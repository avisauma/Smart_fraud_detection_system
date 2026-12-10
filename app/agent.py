import json
import pandas as pd
from .config import DATA
from .ml import score
from .rag import retrieve_policy
def investigate(transaction_id:str):
    df=pd.read_csv(DATA); rows=df[df.transaction_id==transaction_id]
    if rows.empty: return {'error':'Transaction not found'}
    row=rows.iloc[0].to_dict(); features={k:row[k] for k in ['amount','merchant_category','transaction_hour','transactions_last_hour','new_device','device_change_frequency','location_change','country_change','account_age_days','prior_chargebacks','customer_avg_amount']}
    risk=score(features); history=df[df.customer_id==row['customer_id']].sort_values('transaction_timestamp').tail(10)
    policy=retrieve_policy('fraud transaction hold escalation investigation')
    return {'transaction_id':transaction_id,'risk':risk,'customer_history':history[['transaction_id','amount','transaction_timestamp','is_fraud']].to_dict('records'),'policy_references':policy,'recommendation':'Analyst review recommended; do not treat model score as proof of fraud.'}
