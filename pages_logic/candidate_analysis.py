import streamlit as st
from utils.metrics import candidate_experience_breakdown, offer_performance_summary
from utils.charts import create_bar_chart, create_histogram


def show_page(candidates, offers, esign):
    st.title("Candidate Analysis")
    st.write("Explore candidate profiles and diversity metrics across the offer lifecycle.")

    if candidates.empty:
        st.warning("Candidate dataset is not available.")
        return

    experience_breakdown = candidate_experience_breakdown(candidates)
    st.plotly_chart(create_bar_chart(experience_breakdown, x="experience_bucket", y="count", title="Candidate Experience Distribution"), use_container_width=True)

    col1, col2 = st.columns(2)
    department_perf = offer_performance_summary(candidates, "department")
    location_perf = offer_performance_summary(candidates, "location")
    col1.plotly_chart(create_bar_chart(department_perf.head(10), x="department", y="offer_count", title="Candidates by Department"), use_container_width=True)
    col2.plotly_chart(create_bar_chart(location_perf.head(10), x="location", y="offer_count", title="Candidates by Location"), use_container_width=True)

    gender_counts = candidates["gender"].value_counts().reset_index()
    gender_counts.columns = ["gender", "count"]
    st.plotly_chart(create_bar_chart(gender_counts, x="gender", y="count", title="Gender Distribution"), use_container_width=True)

    company_perf = offer_performance_summary(candidates, "company")
    st.plotly_chart(create_bar_chart(company_perf.head(10), x="company", y="offer_count", title="Candidates by Company Experience"), use_container_width=True)
