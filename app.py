import streamlit as st
import pandas as pd
from utils.data_generator import load_or_generate_data
from pages_logic import executive_dashboard, offer_funnel, offer_performance, esign_dashboard, candidate_analysis, validation, export

st.set_page_config(
    page_title="PlaceMux – Offer Funnel Analytics",
    page_icon="📈",
    layout="wide",
)

@st.cache_data(show_spinner=False)
def load_data(force: bool = False):
    return load_or_generate_data(data_dir="data", force=force)


def load_uploaded_frame(uploaded_file):
    try:
        return pd.read_csv(uploaded_file)
    except Exception:
        return None


def main():
    st.sidebar.title("PlaceMux HR Analytics")
    st.sidebar.markdown("Enterprise analytics for offer funnel, e-sign, and candidate validation.")

    regenerate = st.sidebar.button("Regenerate sample dataset")
    if regenerate:
        load_data.cache_clear()
        candidates, offers, esign = load_data(force=True)
        st.sidebar.success("Sample data regenerated.")
    else:
        candidates, offers, esign = load_data()

    st.sidebar.markdown("---")
    st.sidebar.subheader("Upload custom CSV")
    uploaded_candidates = st.sidebar.file_uploader("Candidates CSV", type="csv", key="candidates")
    uploaded_offers = st.sidebar.file_uploader("Offers CSV", type="csv", key="offers")
    uploaded_esign = st.sidebar.file_uploader("E-sign CSV", type="csv", key="esign")

    if uploaded_candidates is not None:
        custom_candidates = load_uploaded_frame(uploaded_candidates)
        if custom_candidates is not None:
            candidates = custom_candidates
        else:
            st.sidebar.error("Unable to parse candidate CSV. Please provide a valid file.")

    if uploaded_offers is not None:
        custom_offers = load_uploaded_frame(uploaded_offers)
        if custom_offers is not None:
            offers = custom_offers
        else:
            st.sidebar.error("Unable to parse offers CSV. Please provide a valid file.")

    if uploaded_esign is not None:
        custom_esign = load_uploaded_frame(uploaded_esign)
        if custom_esign is not None:
            esign = custom_esign
        else:
            st.sidebar.error("Unable to parse e-sign CSV. Please provide a valid file.")

    menu = [
        "Executive Dashboard",
        "Offer Funnel",
        "Offer Performance",
        "E-sign Dashboard",
        "Candidate Analysis",
        "Validation Dashboard",
        "Export",
    ]
    page = st.sidebar.selectbox("Navigation", menu)

    st.sidebar.markdown("---")
    st.sidebar.write("Dataset sizes:")
    st.sidebar.write(f"Candidates: {len(candidates):,}")
    st.sidebar.write(f"Offers: {len(offers):,}")
    st.sidebar.write(f"E-sign records: {len(esign):,}")

    if page == "Executive Dashboard":
        executive_dashboard.show_page(candidates, offers, esign)
    elif page == "Offer Funnel":
        offer_funnel.show_page(candidates, offers, esign)
    elif page == "Offer Performance":
        offer_performance.show_page(candidates, offers, esign)
    elif page == "E-sign Dashboard":
        esign_dashboard.show_page(candidates, offers, esign)
    elif page == "Candidate Analysis":
        candidate_analysis.show_page(candidates, offers, esign)
    elif page == "Validation Dashboard":
        validation.show_page(candidates, offers, esign)
    elif page == "Export":
        export.show_page(candidates, offers, esign)

if __name__ == "__main__":
    main()
