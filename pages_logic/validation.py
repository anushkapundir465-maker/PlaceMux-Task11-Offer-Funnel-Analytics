import streamlit as st
from utils.validation import create_validation_summary, compute_data_quality_score, build_cleaned_dataset


def show_page(candidates, offers, esign):
    st.title("Validation Dashboard")
    st.write("Inspect data quality issues and validate integrity before exporting analytics.")

    report = create_validation_summary(candidates, offers, esign)
    score = compute_data_quality_score(report)

    st.metric("Data Quality Score", f"{score}/100")
    st.dataframe(report, use_container_width=True)

    issues = report.drop(columns=["dataset"]).sum(axis=1)
    if any(issues > 0):
        st.warning("Data validation detected issues in one or more datasets. Review the rows above and use the export tools to extract validated datasets.")
    else:
        st.success("No validation issues found. Dataset is ready for enterprise analysis.")

    st.markdown("### Cleaned dataset preview")
    cleaned = build_cleaned_dataset(candidates, offers, esign)
    st.dataframe(cleaned.head(10), use_container_width=True)
