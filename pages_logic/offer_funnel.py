import streamlit as st
from utils.metrics import compute_funnel_counts, calculate_conversion_table
from utils.charts import create_funnel_chart


def show_page(candidates, offers, esign):
    st.title("Offer Funnel Analytics")
    st.write("Monitor the offer lifecycle from generation to joining with enterprise-level visibility.")

    company_options = ["All"] + sorted(offers["company"].dropna().unique().tolist())
    company = st.selectbox("Select company", company_options, index=0)
    if company != "All":
        offers = offers[offers["company"] == company]

    department_options = ["All"] + sorted(offers["department"].dropna().unique().tolist())
    department = st.selectbox("Select department", department_options, index=0)
    if department != "All":
        offers = offers[offers["department"] == department]

    funnel_counts = compute_funnel_counts(offers)
    stage_labels = list(funnel_counts.keys())
    values = list(funnel_counts.values())

    st.plotly_chart(create_funnel_chart(stage_labels, values), use_container_width=True)
    st.markdown("### Funnel Conversion")
    st.dataframe(calculate_conversion_table(offers), use_container_width=True)

    if offers.empty:
        st.warning("No offer records match the selected filter. Please adjust the company or department selection.")
    else:
        st.success(f"Displaying funnel analytics for {offers.shape[0]:,} offers.")
