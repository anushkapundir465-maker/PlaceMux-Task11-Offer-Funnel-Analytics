import pandas as pd
from datetime import datetime

VALID_OFFER_STATUSES = [
    "Generated", "Sent", "Opened", "E-sign Started", "E-sign Completed",
    "Accepted", "Joined", "Rejected", "Expired", "Cancelled", "Pending"
]
VALID_ESIGN_STATUSES = ["Pending", "Completed", "Rejected", "Expired", "Cancelled"]


def _safe_datetime(series: pd.Series) -> pd.Series:
    return pd.to_datetime(series, errors="coerce")


def validate_offers(offers: pd.DataFrame) -> dict:
    output = {}
    output["missing_values"] = int(offers.isna().sum().sum())
    output["duplicate_rows"] = int(offers.duplicated().sum())
    output["negative_salary"] = int((pd.to_numeric(offers["salary"], errors="coerce") < 0).sum())
    output["missing_candidate_ids"] = int(offers["candidate_id"].isna().sum())
    output["invalid_offer_status"] = int(~offers["offer_status"].isin(VALID_OFFER_STATUSES).sum())
    output["corrupted_offer_dates"] = int(_safe_datetime(offers["offer_date"]).isna().sum())
    output["corrupted_joining_dates"] = int(_safe_datetime(offers["joining_date"]).isna().sum())
    output["future_joining_dates"] = int((pd.to_datetime(offers["joining_date"], errors="coerce") > pd.Timestamp.today()).sum())
    return output


def validate_esign(esign: pd.DataFrame) -> dict:
    output = {}
    output["missing_values"] = int(esign.isna().sum().sum())
    output["duplicate_rows"] = int(esign.duplicated().sum())
    output["invalid_esign_status"] = int(~esign["esign_status"].isin(VALID_ESIGN_STATUSES).sum())
    output["corrupted_start_dates"] = int(_safe_datetime(esign["esign_start"]).isna().sum())
    output["corrupted_completed_dates"] = int(_safe_datetime(esign["esign_completed"]).isna().sum())
    output["invalid_duration"] = int((pd.to_numeric(esign["signing_duration_hours"], errors="coerce") < 0).sum())
    return output


def validate_candidates(candidates: pd.DataFrame) -> dict:
    output = {}
    output["missing_values"] = int(candidates.isna().sum().sum())
    output["duplicate_rows"] = int(candidates.duplicated().sum())
    output["corrupted_application_dates"] = int(_safe_datetime(candidates["application_date"]).isna().sum())
    output["corrupted_interview_dates"] = int(_safe_datetime(candidates["interview_date"]).isna().sum())
    return output


def create_validation_summary(candidates: pd.DataFrame, offers: pd.DataFrame, esign: pd.DataFrame) -> pd.DataFrame:
    report = []
    offer_validation = validate_offers(offers)
    esign_validation = validate_esign(esign)
    candidate_validation = validate_candidates(candidates)

    report.append({"dataset": "Candidates", **candidate_validation})
    report.append({"dataset": "Offers", **offer_validation})
    report.append({"dataset": "E-Sign", **esign_validation})
    return pd.DataFrame(report)


def compute_data_quality_score(summary_df: pd.DataFrame) -> int:
    penalties = summary_df.drop(columns=["dataset"]).sum().sum()
    score = max(0, 100 - int(penalties * 1.5))
    return score


def build_cleaned_dataset(candidates: pd.DataFrame, offers: pd.DataFrame, esign: pd.DataFrame) -> pd.DataFrame:
    candidates_clean = candidates.drop_duplicates(subset=["candidate_id"]).copy()
    offers_clean = offers.drop_duplicates().copy()
    offers_clean["salary"] = pd.to_numeric(offers_clean["salary"], errors="coerce")
    median_salary = offers_clean["salary"].loc[offers_clean["salary"] > 0].median()
    offers_clean["salary"] = offers_clean["salary"].fillna(median_salary)
    offers_clean["salary"] = offers_clean["salary"].abs().fillna(median_salary)

    esign_clean = esign.drop_duplicates().copy()
    merged = offers_clean.merge(esign_clean, on=["offer_id", "candidate_id"], how="left", suffixes=("", "_esign"))
    merged = merged.merge(candidates_clean, on="candidate_id", how="left", suffixes=("", "_candidate"))
    return merged
