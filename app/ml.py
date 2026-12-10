import joblib, pandas as pd
from .config import MODEL_DIR
MODEL_VERSION='1.0.0'
model=joblib.load(MODEL_DIR/'fraud_model.joblib')
anomaly=joblib.load(MODEL_DIR/'isolation_forest.joblib')
def score(payload):
    row=pd.DataFrame([payload]); p=float(model.predict_proba(row)[0][1]); anomaly_flag=int(anomaly.predict(row)[0] == -1)
    band='High' if p>=.70 else ('Medium' if p>=.30 else 'Low')
    # Transparent, rule-based evidence indicators alongside model score
    evidence=[]
    for k,label in [('new_device','New device'),('location_change','Location changed'),('country_change','Country changed')]:
        if payload.get(k): evidence.append(label)
    if payload.get('amount',0)>max(10000,3*payload.get('customer_avg_amount',1)): evidence.append('Amount is unusually high versus customer average')
    if payload.get('transactions_last_hour',0)>=5: evidence.append('High transaction velocity')
    return {'fraud_probability':round(p,5),'risk_band':band,'model_version':MODEL_VERSION,'anomaly_flag':anomaly_flag,'evidence':evidence}
