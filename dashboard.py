
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

from app.config import DATA
from app.ml import score, MODEL_VERSION


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Smart Fraud Detection System",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0e1726;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #19283d;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# MODEL FEATURES
# =====================================================

FEATURES = [
    "amount",
    "merchant_category",
    "transaction_hour",
    "transactions_last_hour",
    "new_device",
    "device_change_frequency",
    "location_change",
    "country_change",
    "account_age_days",
    "prior_chargebacks",
    "customer_avg_amount"
]

NUMERIC_COLUMNS = [
    "amount",
    "transaction_hour",
    "transactions_last_hour",
    "new_device",
    "device_change_frequency",
    "location_change",
    "country_change",
    "account_age_days",
    "prior_chargebacks",
    "customer_avg_amount",
    "is_fraud"
]


# =====================================================
# LOAD AND PREPARE DATA
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA)


def prepare_data(data):
    data = data.copy()

    for column in NUMERIC_COLUMNS:
        if column in data.columns:
            data[column] = pd.to_numeric(
                data[column], errors="coerce"
            )

    if "amount" in data.columns:
        data["amount"] = data["amount"].fillna(0)

    if "is_fraud" in data.columns:
        data["is_fraud"] = (
            data["is_fraud"].fillna(0).astype(int)
        )

    for column in FEATURES:
        if column not in data.columns:
            raise ValueError(
                f"Required model column missing: {column}"
            )

    return data


if "working_df" not in st.session_state:
    st.session_state["working_df"] = prepare_data(load_data())

df = prepare_data(st.session_state["working_df"])


# =====================================================
# GENERATE ML PREDICTIONS
# =====================================================

@st.cache_data
def generate_predictions(data):
    results = []

    for _, row in data.iterrows():
        payload = {}

        for column in FEATURES:
            value = row[column]

            if pd.isna(value):
                value = 0

            if isinstance(value, np.generic):
                value = value.item()

            payload[column] = value

        try:
            result = score(payload)

            results.append({
                "ML_Fraud_Probability": result["fraud_probability"],
                "ML_Risk_Band": result["risk_band"],
                "Anomaly_Flag": result["anomaly_flag"],
                "ML_Evidence": ", ".join(result["evidence"])
            })

        except Exception as error:
            results.append({
                "ML_Fraud_Probability": np.nan,
                "ML_Risk_Band": "Error",
                "Anomaly_Flag": 0,
                "ML_Evidence": str(error)
            })

    return pd.DataFrame(results, index=data.index)


try:
    predictions = generate_predictions(df)

    df["ML_Fraud_Probability"] = predictions[
        "ML_Fraud_Probability"
    ]
    df["ML_Risk_Band"] = predictions["ML_Risk_Band"]
    df["Anomaly_Flag"] = predictions["Anomaly_Flag"]
    df["ML_Evidence"] = predictions["ML_Evidence"]

except Exception as error:
    st.error(f"Prediction error: {error}")
    st.stop()


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("🛡️ Smart Fraud Detection")

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Overview",
        "Transaction Analysis",
        "Fraud Detection",
        "Risk Analysis",
        "Dataset Explorer",
        "ML Prediction Results",
        "Charts and Visualizations"
    ]
)

st.sidebar.divider()
st.sidebar.write(f"Model Version: {MODEL_VERSION}")
st.sidebar.write("Dataset: transactions.csv")


# =====================================================
# COMMON METRICS
# =====================================================

total = len(df)
fraud = int((df["is_fraud"] == 1).sum())
genuine = int((df["is_fraud"] == 0).sum())

fraud_rate = fraud / total * 100 if total else 0
total_amount = df["amount"].sum()
average_amount = df["amount"].mean() if total else 0


# =====================================================
# OVERVIEW
# =====================================================

if page == "Overview":

    st.title("🛡️ Smart Fraud Detection System")
    st.subheader("Machine Learning Based Transaction Monitoring Dashboard")

    st.markdown("### Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Transactions", f"{total:,}")
    c2.metric("Genuine Transactions", f"{genuine:,}")
    c3.metric("Fraud Transactions", f"{fraud:,}")

    c4, c5, c6 = st.columns(3)

    c4.metric("Fraud Rate", f"{fraud_rate:.2f}%")
    c5.metric("Total Transaction Amount", f"₹{total_amount:,.2f}")
    c6.metric("Average Transaction Amount", f"₹{average_amount:,.2f}")

    st.markdown("### Transaction Distribution")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.pie(
            names=["Genuine", "Fraud"],
            values=[genuine, fraud],
            title="Fraud vs Genuine Transactions",
            hole=0.45
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.histogram(
            df,
            x="amount",
            color="is_fraud",
            title="Transaction Amount Distribution",
            labels={"is_fraud": "Fraud Label"}
        )
        st.plotly_chart(fig, use_container_width=True)


# =====================================================
# TRANSACTION ANALYSIS
# =====================================================

elif page == "Transaction Analysis":

    st.title("📊 Transaction Analysis")

    col1, col2 = st.columns(2)

    with col1:
        payment_counts = df["payment_type"].value_counts().reset_index()
        payment_counts.columns = ["Payment Type", "Transactions"]

        fig = px.bar(
            payment_counts,
            x="Payment Type",
            y="Transactions",
            title="Transactions by Payment Type"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        merchant_counts = (
            df["merchant_category"].value_counts().reset_index()
        )
        merchant_counts.columns = ["Merchant Category", "Transactions"]

        fig = px.bar(
            merchant_counts,
            x="Merchant Category",
            y="Transactions",
            title="Transactions by Merchant Category"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Transaction Records")

    st.dataframe(df, use_container_width=True)


# =====================================================
# FRAUD DETECTION
# =====================================================

elif page == "Fraud Detection":

    st.title("🚨 Fraud Detection")

    threshold = st.slider(
        "Fraud Probability Threshold",
        min_value=0.0,
        max_value=1.0,
        value=0.50,
        step=0.05
    )

    flagged = df[
        df["ML_Fraud_Probability"] >= threshold
    ]

    st.metric("ML Flagged Transactions", len(flagged))

    st.markdown("### Flagged Transactions")

    st.dataframe(
        flagged,
        use_container_width=True
    )

    st.markdown("### Actual Fraud Labels")

    actual_fraud = df[df["is_fraud"] == 1]

    st.dataframe(
        actual_fraud,
        use_container_width=True
    )


# =====================================================
# RISK ANALYSIS
# =====================================================

elif page == "Risk Analysis":

    st.title("⚠️ Risk Analysis")

    risk_counts = (
        df["ML_Risk_Band"].value_counts().reset_index()
    )
    risk_counts.columns = ["Risk Band", "Count"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "High Risk",
        int((df["ML_Risk_Band"] == "High").sum())
    )
    col2.metric(
        "Medium Risk",
        int((df["ML_Risk_Band"] == "Medium").sum())
    )
    col3.metric(
        "Low Risk",
        int((df["ML_Risk_Band"] == "Low").sum())
    )

    fig = px.bar(
        risk_counts,
        x="Risk Band",
        y="Count",
        title="ML Risk Band Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### High Risk Transactions")

    high_risk = df[df["ML_Risk_Band"] == "High"]

    st.dataframe(
        high_risk,
        use_container_width=True
    )

    st.markdown("### Anomaly Detection")

    anomalies = df[df["Anomaly_Flag"] == 1]

    st.metric("Anomalous Transactions", len(anomalies))

    st.dataframe(
        anomalies,
        use_container_width=True
    )


# =====================================================
# DATASET EXPLORER + EDIT DATASET
# =====================================================

elif page == "Dataset Explorer":

    st.title("🗂️ Dataset Explorer")

    st.markdown("### Dataset Information")

    c1, c2, c3 = st.columns(3)

    c1.metric("Rows", df.shape[0])
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing Values", int(df.isnull().sum().sum()))

    st.markdown("### Edit Transaction Data")

    st.info(
        "Change values below and click Apply Changes. "
        "Fraud/Genuine counts and ML predictions will update."
    )

    with st.form("edit_dataset_form"):

        edited_df = st.data_editor(
            st.session_state["working_df"],
            use_container_width=True,
            num_rows="dynamic",
            key="dataset_editor"
        )

        apply_changes = st.form_submit_button(
            "Apply Changes"
        )

    if apply_changes:

        try:
            updated_df = prepare_data(edited_df)

            if not updated_df["is_fraud"].isin([0, 1]).all():
                st.error("is_fraud values must be 0 or 1.")

            else:
                st.session_state["working_df"] = updated_df.copy()

                generate_predictions.clear()

                st.success("Dataset updated successfully!")

                st.rerun()

        except Exception as error:
            st.error(f"Could not update dataset: {error}")


    st.markdown("### Dataset Preview")

    st.dataframe(
        df.head(100),
        use_container_width=True
    )

    st.markdown("### Missing Values")

    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]

    st.dataframe(missing, use_container_width=True)

    st.markdown("### Statistical Summary")

    st.dataframe(
        df.describe(include="all").T,
        use_container_width=True
    )

    csv_data = st.session_state["working_df"].to_csv(index=False)

    st.download_button(
        "Download Updated Dataset",
        data=csv_data,
        file_name="updated_transactions.csv",
        mime="text/csv"
    )


# =====================================================
# ML PREDICTION RESULTS
# =====================================================

elif page == "ML Prediction Results":

    st.title("🤖 ML Prediction Results")

    valid = df["ML_Fraud_Probability"].notna()

    y_true = df.loc[valid, "is_fraud"].astype(int)

    y_pred = (
        df.loc[valid, "ML_Fraud_Probability"] >= 0.50
    ).astype(int)

    if len(y_true) > 0:

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Accuracy",
            f"{accuracy_score(y_true, y_pred) * 100:.2f}%"
        )
        c2.metric(
            "Precision",
            f"{precision_score(y_true, y_pred, zero_division=0) * 100:.2f}%"
        )
        c3.metric(
            "Recall",
            f"{recall_score(y_true, y_pred, zero_division=0) * 100:.2f}%"
        )
        c4.metric(
            "F1 Score",
            f"{f1_score(y_true, y_pred, zero_division=0) * 100:.2f}%"
        )

        st.markdown("### Confusion Matrix")

        cm = confusion_matrix(
            y_true,
            y_pred,
            labels=[0, 1]
        )

        fig = px.imshow(
            cm,
            text_auto=True,
            x=["Predicted Genuine", "Predicted Fraud"],
            y=["Actual Genuine", "Actual Fraud"],
            title="Confusion Matrix"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Classification Report")

        report = classification_report(
            y_true,
            y_pred,
            output_dict=True,
            zero_division=0
        )

        st.dataframe(
            pd.DataFrame(report).T,
            use_container_width=True
        )

    else:
        st.warning("No valid ML predictions available.")

    st.markdown("### Individual ML Predictions")

    st.dataframe(
        df[
            [
                "transaction_id",
                "amount",
                "ML_Fraud_Probability",
                "ML_Risk_Band",
                "Anomaly_Flag"
            ]
        ],
        use_container_width=True
    )


# =====================================================
# CHARTS AND VISUALIZATIONS
# =====================================================

elif page == "Charts and Visualizations":

    st.title("📈 Charts and Visualizations")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df,
            x="amount",
            color="is_fraud",
            title="Amount vs Fraud"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.scatter(
            df,
            x="transactions_last_hour",
            y="amount",
            color="ML_Risk_Band",
            title="Transaction Velocity vs Amount"
        )
        st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        fig = px.box(
            df,
            x="is_fraud",
            y="amount",
            title="Fraud vs Genuine Amount"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        fig = px.histogram(
            df,
            x="prior_chargebacks",
            color="is_fraud",
            title="Prior Chargebacks Analysis"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Correlation Heatmap")

    numeric_df = df.select_dtypes(include=np.number)

    if not numeric_df.empty:
        correlation = numeric_df.corr()

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            title="Feature Correlation Heatmap"
        )

        st.plotly_chart(fig, use_container_width=True)


# =====================================================
# FOOTER
# =====================================================

st.sidebar.divider()
st.sidebar.caption("Smart Fraud Detection System")
st.sidebar.caption("Machine Learning Transaction Monitoring")
