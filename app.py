import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Isolation Forest Dashboard",
    page_icon="🚨",
    layout="wide"
)

df = pd.read_csv(
    "data/anomaly_detected.csv"
)

st.title("🚨 Credit Card Fraud Detection")

total = len(df)

normal = len(df[df["Anomaly"] == 1])

anomaly = len(df[df["Anomaly"] == -1])

c1, c2, c3 = st.columns(3)

c1.metric(
    "Total Transactions",
    total
)

c2.metric(
    "Normal",
    normal
)

c3.metric(
    "Anomalies",
    anomaly
)

st.divider()

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Overview",
        "Anomalies",
        "Dataset"
    ]
)

if page == "Overview":

    st.subheader("Transaction Summary")

    summary = pd.DataFrame({
        "Category": [
            "Normal",
            "Anomaly"
        ],
        "Count": [
            normal,
            anomaly
        ]
    })

    st.dataframe(summary)

elif page == "Anomalies":

    st.subheader("Detected Fraudulent Transactions")

    anomalies = df[
        df["Anomaly"] == -1
    ]

    st.dataframe(
        anomalies,
        use_container_width=True
    )

elif page == "Dataset":

    st.subheader("Complete Dataset")

    st.dataframe(
        df.head(100),
        use_container_width=True
    )echo data/*.csv > .gitignore