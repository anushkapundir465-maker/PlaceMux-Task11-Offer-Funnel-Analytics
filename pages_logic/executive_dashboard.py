import streamlit as st
from utils.metrics import compute_executive_kpis, monthly_offer_trend
from utils.charts import create_line_chart, create_bar_chart


def show_page(candidates, offers, esign):
    st.title("PlaceMux Executive Dashboard")
    st.write("A modern HR analytics workspace for offer funnel health, signing performance, and recruiter alignment.")
    kpis = compute_executive_kpis(offers, esign)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Offers", f"{kpis['total_offers']:,}")
    col2.metric("Offer Acceptance Rate", f"{kpis['offer_acceptance_rate']}%")
    col3.metric("Offer Conversion Rate", f"{kpis['offer_conversion_rate']}%")
    col4.metric("Average Offer Value", f"${kpis['average_offer_value']:,}")

    col5, col6, col7, col8 = st.columns(4)
    col5.metric("Joining Rate", f"{kpis['joining_rate']}%")
    col6.metric("Pending Offers", f"{kpis['pending_offers']:,}")
    col7.metric("Rejected Offers", f"{kpis['rejected_offers']:,}")
    col8.metric("Completed E-sign %", f"{kpis['completed_esign_pct']}%")

    st.markdown("---")
    st.subheader("Offer Momentum & Monthly Trend")
    trend = monthly_offer_trend(offers)
    st.plotly_chart(create_line_chart(trend, x="month", y="offers", title="Monthly Offer Volume"), use_container_width=True)

    st.subheader("Top Hiring Segments")
    top_company = offers["company"].value_counts().nlargest(5).rename_axis("company").reset_index(name="offers")
    top_department = offers["department"].value_counts().nlargest(5).rename_axis("department").reset_index(name="offers")
    col9, col10 = st.columns(2)
    col9.dataframe(top_company, use_container_width=True)
    col10.dataframe(top_department, use_container_width=True)

    st.markdown("---")
    st.subheader("Recruitment Leadership Pulse")
    top_recruiters = offers["recruiter"].value_counts().nlargest(6).rename_axis("recruiter").reset_index(name="offers")
    st.plotly_chart(create_bar_chart(top_recruiters, x="recruiter", y="offers", title="Top Recruiters by Offer Volume"), use_container_width=True)
