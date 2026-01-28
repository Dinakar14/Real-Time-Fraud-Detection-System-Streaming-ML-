import streamlit as st
import pandas as pd
from kafka import KafkaConsumer
import json
import time

st.set_page_config(
    page_title="Real-Time Fraud Detection",
    layout="wide"
)

st.title("🚨 Real-Time Fraud Detection Dashboard")

# ---- Kafka Consumer ----
consumer = KafkaConsumer(
    "transactions",
    bootstrap_servers="kafka:9092",
    value_deserializer=lambda x: json.loads(x.decode("utf-8")),
    auto_offset_reset="latest",
    enable_auto_commit=True
)

# ---- Session state ----
if "data" not in st.session_state:
    st.session_state.data = []

placeholder = st.empty()

# ---- Streaming Loop ----
for msg in consumer:
    st.session_state.data.append(msg.value)

    df = pd.DataFrame(st.session_state.data)

    # Fraud rule (same as Spark)
    df["fraud"] = (df["amount"] > 7000) | (df["is_foreign"] == 1)

    with placeholder.container():

        # --- METRICS ---
        col1, col2, col3 = st.columns(3)

        col1.metric("📦 Total Transactions", len(df))
        col2.metric("🚨 Fraud Count", int(df["fraud"].sum()))
        col3.metric("✅ Safe Count", int((~df["fraud"]).sum()))

        st.divider()

        # --- TABLE ---
        st.subheader("📋 Live Transactions")
        st.dataframe(
            df.tail(20)
            .style.applymap(
                lambda x: "background-color: #ffcccc" if x is True else "",
                subset=["fraud"]
            ),
            use_container_width=True
        )

        st.divider()

        # --- CHARTS ---
        col4, col5 = st.columns(2)

        with col4:
            st.subheader("📈 Transaction Amounts (Time)")
            st.line_chart(df[["tx_id", "amount"]].set_index("tx_id"))

        with col5:
            st.subheader("📊 Fraud vs Safe")
            count_df = df["fraud"].value_counts().rename(
                index={True: "Fraud", False: "Safe"}
            )
            st.bar_chart(count_df)

    time.sleep(1)
