import streamlit as st
import pandas as pd
from utils.metrics import esign_metrics
from utils.charts import create_bar_chart, create_pie_chart


def show_page(candidates, offers, esign):
    st.title("E-sign Dashboard")
    st.write("Track real-time signing throughput and identify signatures that need action.")

    if esign.empty:
        st.warning("E-sign dataset is not available.")
        return

    metrics = esign_metrics(esign)
    status_counts = pd.Series(metrics["status_counts"]).reset_index()
    status_counts.columns = ["status", "count"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total E-sign Records", f"{metrics['total_esign_records']:,}")
    col2.metric("Average Signing Time", f"{metrics['average_signing_time']} hrs")
    col3.metric("Completed Signatures", f"{status_counts.loc[status_counts['status'] == 'Completed', 'count'].squeeze() if 'Completed' in status_counts['status'].values else 0:,}")

    st.plotly_chart(create_pie_chart(status_counts, names="status", values="count", title="E-sign Status Breakdown"), use_container_width=True)

    pending_df = esign[esign["esign_status"] == "Pending"]
    completed_df = esign[esign["esign_status"] == "Completed"]
    rejected_df = esign[esign["esign_status"] == "Rejected"]

    st.markdown("### Pending, Completed, Rejected")
    st.write(f"Pending records: {pending_df.shape[0]:,}")
    st.write(f"Completed records: {completed_df.shape[0]:,}")
    st.write(f"Rejected records: {rejected_df.shape[0]:,}")

    if not completed_df.empty:
        completed_by_recruiter = completed_df["candidate_id"].value_counts().head(10)
        st.plotly_chart(create_bar_chart(completed_df, x="esign_status", y="signing_duration_hours", title="Signing Duration Distribution"), use_container_width=True)
