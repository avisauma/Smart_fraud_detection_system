from pathlib import Path
import json, joblib, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score, recall_score, f1_score, average_precision_score, roc_auc_score
ROOT=Path(__file__).resolve().parent; df=pd.read_csv(ROOT/'data/transactions.csv')
features=['amount','merchant_category','transaction_hour','transactions_last_hour','new_device','device_change_frequency','location_change','country_change','account_age_days','prior_chargebacks','customer_avg_amount']; num=[x for x in features if x!='merchant_category']
prep=ColumnTransformer([('num',Pipeline([('imp',SimpleImputer(strategy='median')),('scale',StandardScaler())]),num),('cat',Pipeline([('imp',SimpleImputer(strategy='most_frequent')),('oh',OneHotEncoder(handle_unknown='ignore'))]),['merchant_category'])])
Xtr,Xte,ytr,yte=train_test_split(df[features],df.is_fraud,test_size=.2,random_state=42,stratify=df.is_fraud); out={}
for name,clf in [('logistic_regression',LogisticRegression(max_iter=1000,class_weight='balanced')),('random_forest',RandomForestClassifier(n_estimators=220,class_weight='balanced',random_state=42))]:
 pipe=Pipeline([('prep',prep),('model',clf)]); pipe.fit(Xtr,ytr); pred=pipe.predict(Xte); prob=pipe.predict_proba(Xte)[:,1]; joblib.dump(pipe,ROOT/f'models/{name}.joblib'); out[name]={'precision':float(precision_score(yte,pred,zero_division=0)),'recall':float(recall_score(yte,pred,zero_division=0)),'f1':float(f1_score(yte,pred,zero_division=0)),'pr_auc':float(average_precision_score(yte,prob)),'roc_auc':float(roc_auc_score(yte,prob))}
joblib.dump(joblib.load(ROOT/'models/random_forest.joblib'),ROOT/'models/fraud_model.joblib'); iso=Pipeline([('prep',prep),('model',IsolationForest(contamination=max(.01,float(df.is_fraud.mean())),random_state=42))]); iso.fit(df[features]); joblib.dump(iso,ROOT/'models/isolation_forest.joblib'); (ROOT/'models/evaluation_metrics.json').write_text(json.dumps(out,indent=2)); print(json.dumps(out,indent=2))
