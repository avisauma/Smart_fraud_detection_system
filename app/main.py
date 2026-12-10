import pandas as pd
from fastapi import FastAPI, HTTPException
from .config import DATA
from .database import init_db,connect,audit
from .schemas import TransactionInput,InvestigationInput,AgentChatInput,ApprovalInput
from .ml import score,MODEL_VERSION
from .agent import investigate
app=FastAPI(title='Smart Fraud Detection System',version='1.0.0')
init_db()
@app.get('/')
def home(): return {'message':'Smart Fraud Detection System API'}
@app.get('/health')
def health(): return {'status':'healthy'}
@app.get('/transactions')
def transactions(limit:int=100): return pd.read_csv(DATA).head(max(1,min(limit,1000))).to_dict('records')
@app.get('/transactions/{transaction_id}')
def transaction(transaction_id:str):
    df=pd.read_csv(DATA); r=df[df.transaction_id==transaction_id]
    if r.empty: raise HTTPException(404,'Transaction not found')
    return r.iloc[0].to_dict()
@app.get('/transactions/{transaction_id}/risk')
def transaction_risk(transaction_id:str):
    df=pd.read_csv(DATA); r=df[df.transaction_id==transaction_id]
    if r.empty: raise HTTPException(404,'Transaction not found')
    row=r.iloc[0]; keys=['amount','merchant_category','transaction_hour','transactions_last_hour','new_device','device_change_frequency','location_change','country_change','account_age_days','prior_chargebacks','customer_avg_amount']
    result=score({k:row[k] for k in keys}); result['evidence_source']='model indicators and transaction fields'; return result
@app.post('/predict')
def predict(payload:TransactionInput):
    result=score(payload.model_dump())
    with connect() as c: c.execute('INSERT INTO predictions(transaction_id,model_version,probability,risk_band) VALUES(?,?,?,?)',(None,MODEL_VERSION,result['fraud_probability'],result['risk_band']))
    audit('prediction',result); return result
@app.post('/investigations')
def create_investigation(payload:InvestigationInput):
    result=investigate(payload.transaction_id)
    if 'error' in result: raise HTTPException(404,result['error'])
    with connect() as c:
        cur=c.execute('INSERT INTO investigations(transaction_id,summary,evidence,status,analyst) VALUES(?,?,?,?,?)',(payload.transaction_id,'Automated evidence summary',str(result),'PENDING_REVIEW',payload.analyst)); iid=cur.lastrowid
    audit('investigation_created',{'id':iid,'transaction_id':payload.transaction_id}); return {'investigation_id':iid,**result}
@app.post('/agent/chat')
def agent_chat(payload:AgentChatInput):
    result=investigate(payload.transaction_id)
    if 'error' in result: raise HTTPException(404,result['error'])
    result['response']=f"{payload.question}: review risk score, customer history and retrieved policy evidence. Analyst decision is required."
    audit('agent_chat',payload.transaction_id); return result
@app.post('/actions/{action_id}/approve')
def approve_action(action_id:int,payload:ApprovalInput):
    with connect() as c:
        row=c.execute('SELECT action_id,approval_status FROM actions WHERE action_id=?',(action_id,)).fetchone()
        if not row: raise HTTPException(404,'Action not found. Create an action record before approval.')
        c.execute("UPDATE actions SET approva
                  l_status='APPROVED',executed_at=CURRENT_TIMESTAMP WHERE action_id=?",(action_id,))
    audit('action_approved',{'action_id':action_id,'approved_by':payload.approved_by}); return {'action_id':action_id,'approval_status':'APPROVED','approved_by':payload.approved_by}
