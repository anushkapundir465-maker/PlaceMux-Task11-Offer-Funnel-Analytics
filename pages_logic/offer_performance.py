import streamlit as st
from utils.metrics import offer_performance_summary, monthly_offer_trend, offer_value_summary
from utils.charts import create_bar_chart, create_histogram, create_box_plot, create_line_chart


def show_page(candidates, offers, esign):
    st.title("Offer Performance")
    st.write("Slice offer success by company, department, location and recruiter for operational decision-making.")

    if offers.empty:
        st.warning("Offer dataset is not available.")
        return

    tab_company, tab_department, tab_location, tab_recruiter = st.tabs([
        "Company", "Department", "Location", "Recruiter"
    ])

    with tab_company:
        company_perf = offer_performance_summary(offers, "company")
        st.plotly_chart(create_bar_chart(company_perf.head(10), x="company", y="offer_count", title="Company Offer Volume"), use_container_width=True)

    with tab_department:
        department_perf = offer_performance_summary(offers, "department")
        st.plotly_chart(create_bar_chart(department_perf.head(10), x="department", y="offer_count", title="Department Offer Volume"), use_container_width=True)

    with tab_location:
        location_perf = offer_performance_summary(offers, "location")
        st.plotly_chart(create_bar_chart(location_perf.head(10), x="location", y="offer_count", title="Location Offer Volume"), use_container_width=True)

    with tab_recruiter:
        recruiter_perf = offer_performance_summary(offers, "recruiter")
        st.plotly_chart(create_bar_chart(recruiter_perf.head(10), x="recruiter", y="offer_count", title="Recruiter Offer Volume"), use_container_width=True)

    st.markdown("---")
    st.subheader("Offer Value Analysis")
    values = offer_value_summary(offers)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Highest Offer", f"${values['highest']:,}")
    col2.metric("Lowest Offer", f"${values['lowest']:,}")
    col3.metric("Average Offer", f"${values['average']:,}")
    col4.metric("Median Offer", f"${values['median']:,}")

    st.plotly_chart(create_histogram(offers, x="salary", title="Salary Distribution"), use_container_width=True)
    st.plotly_chart(create_box_plot(offers, x="department", y="salary", title="Salary Spread by Department"), use_container_width=True)

    trend = monthly_offer_trend(offers)
    st.plotly_chart(create_line_chart(trend, x="month", y="offers", title="Offer Volume Trend"), use_container_width=True)
