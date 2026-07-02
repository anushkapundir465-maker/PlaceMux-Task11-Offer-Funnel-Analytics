import streamlit as st
import pandas as pd
from io import BytesIO
from utils.validation import build_cleaned_dataset, create_validation_summary


def _convert_df_to_csv(df: pd.DataFrame) -> bytes:
    return df.to_csv(index=False).encode("utf-8")


def _convert_df_to_excel(df: pd.DataFrame, sheet_name: str = "Report") -> bytes:
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name=sheet_name, index=False)
    return output.getvalue()


def show_page(candidates, offers, esign):
    st.title("Export Dashboard")
    st.write("Download validated datasets and executive reports in CSV or Excel format.")

    cleaned = build_cleaned_dataset(candidates, offers, esign)
    validation_report = create_validation_summary(candidates, offers, esign)

    st.markdown("### Cleaned Data Export")
    csv_bytes = _convert_df_to_csv(cleaned)
    excel_bytes = _convert_df_to_excel(cleaned, sheet_name="Cleaned Data")

    col1, col2 = st.columns(2)
    col1.download_button("Download Cleaned Dataset (CSV)", csv_bytes, "placemux_cleaned_dataset.csv", "text/csv")
    col2.download_button("Download Cleaned Dataset (Excel)", excel_bytes, "placemux_cleaned_dataset.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

    st.markdown("### Validation Report Export")
    validation_csv = _convert_df_to_csv(validation_report)
    validation_excel = _convert_df_to_excel(validation_report, sheet_name="Validation Report")
    col3, col4 = st.columns(2)
    col3.download_button("Download Validation Report (CSV)", validation_csv, "placemux_validation_report.csv", "text/csv")
    col4.download_button("Download Validation Report (Excel)", validation_excel, "placemux_validation_report.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

    st.markdown("### Raw dataset downloads")
    if st.button("Reload raw data from disk"):
        st.experimental_rerun()

    st.write("Use the export tools above to download datasets that are formatted for enterprise reporting and auditing.")
