# Smart Fraud Detection System
## Original project concept
This project is the renamed version of the supplied **FinGuard AI – AI-Powered Financial Fraud Detection & Investigation Agent** PRD. Only the display/project name is changed; the PRD scope and terminology are retained.

## Objectives and modules
1. Validate and ingest transaction records.
2. Engineer transaction, velocity, behavior, device, location and history features.
3. Predict suspicious transactions with supervised ML and detect unusual patterns with anomaly detection.
4. Return fraud probability, risk band and model evidence.
5. Investigate using transaction/customer tools and approved policy retrieval (RAG starter).
6. Generate structured investigation reports.
7. Route sensitive actions through human approval.
8. Store prediction, investigation, action and audit records.

## Algorithms
Logistic Regression baseline, Random Forest, XGBoost/LightGBM as candidate production alternatives, Isolation Forest anomaly detection, and calibrated/ensemble scoring as future extension.

## Evaluation
Use precision, recall, F1, PR-AUC, ROC-AUC and probability calibration. Handle class imbalance with stratified split and class weighting; accuracy is not the primary metric.

## Technologies
Python, Pandas, Scikit-learn, FastAPI, SQL/SQLite, RAG policy documents and Power BI.

## Important implementation status
This ZIP contains a runnable academic MVP for Random Forest/Logistic Regression/Isolation Forest, API endpoints, keyword-based policy retrieval, investigation synthesis, approval record endpoint, audit log and Power BI data. XGBoost/LightGBM, embedding/vector-database RAG, production-grade agent tool calling, calibrated ensemble, real freeze execution, streaming and enterprise security are specified as extension points and are not falsely represented as complete.
