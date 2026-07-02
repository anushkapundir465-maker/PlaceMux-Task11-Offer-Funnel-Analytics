# PlaceMux – Offer Funnel Analytics & E-Sign Dashboard

## Project Overview
PlaceMux is an enterprise-grade HR analytics product built for HR leaders and recruitment operations teams. It delivers offer funnel visibility, e-sign workflow analytics, candidate profiling, performance dashboards, and data validation for modern talent acquisition workflows.

## Business Problem
HR teams struggle to track offer progression, e-sign completion, and candidate acceptance across distributed recruiters and business units. Manual reporting creates delays, missed signals, and poor candidate experience.

## Business Solution
This dashboard centralizes offer and e-sign workflow metrics, visualizes funnel conversion, highlights performance by company, department, recruiter, and location, and proactively flags data quality issues.

## Folder Structure
- `app.py` — streamlit application entry point
- `requirements.txt` — python dependencies
- `README.md` — project documentation
- `data/` — generated enterprise data sets
- `utils/` — reusable helpers for data generation, metrics, charts, validation
- `pages_logic/` — page modules for each analytic dashboard section
- `screenshots/` — optional storyboards or UI examples

## Installation
1. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run
```bash
streamlit run app.py
```

## Dashboard Features
- Executive Dashboard with HR offer KPIs
- Interactive offer funnel visualization
- Offer performance by company, department, recruiter, and location
- E-sign workflow dashboard with pending, completed, rejected, and expired analytics
- Candidate analysis by experience, department, gender, location, and company
- Offer value analysis and salary distribution
- Data validation with missing values, duplicates, invalid statuses, and date issues
- Export cleaned datasets and reports to CSV/Excel

## Edge Cases
- Duplicate offer records
- Missing salary values
- Negative salary values
- Future joining dates
- Invalid offer and e-sign statuses
- Missing candidate IDs
- Corrupted date strings

## Scalability
- Uses `st.cache_data` for dataset loading
- Vectorized pandas operations for performance
- Designed to support 100,000+ rows with filter-based rendering

## Business Impact
- Faster decision-making for offer pipeline health
- Improved recruiter accountability and funnel conversion
- Early detection of e-sign risk and candidate dropout
- Better HR reporting with clean, validated analytics

## Future Improvements
- Add role-level and seniority forecasting
- Add real-time API ingestion for ATS/E-sign platforms
- Add automated alerting for critical funnel drops
- Add cohort analysis by hiring manager and business unit
