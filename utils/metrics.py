import numpy as np
import pandas as pd

STAGE_ORDER = [
    "Generated", "Sent", "Opened", "E-sign Started", "E-sign Completed",
    "Accepted", "Joined"
]


def safe_percent(value: int, total: int) -> float:
    if total == 0:
        return 0.0
    return round(value / total * 100, 1)


def compute_executive_kpis(offers: pd.DataFrame, esign: pd.DataFrame) -> dict:
    total_offers = len(offers)
    accepted = offers[offers["offer_status"] == "Accepted"].shape[0]
    joined = offers[offers["offer_status"] == "Joined"].shape[0]
    pending = offers[offers["offer_status"].isin(["Generated", "Sent", "Opened", "E-sign Started", "Pending"])].shape[0]
    rejected = offers[offers["offer_status"] == "Rejected"].shape[0]
    completed_esign = esign[esign["esign_status"] == "Completed"].shape[0]

    salary_series = pd.to_numeric(offers["salary"], errors="coerce")
    avg_offer_value = round(salary_series[salary_series > 0].mean() or 0, 0)
    acceptance_rate = safe_percent(accepted, total_offers)
    conversion_rate = safe_percent(joined, total_offers)
    joining_rate = safe_percent(joined, max(accepted, 1))
    completed_esign_pct = safe_percent(completed_esign, len(esign))

    return {
        "total_offers": int(total_offers),
        "offer_acceptance_rate": acceptance_rate,
        "offer_conversion_rate": conversion_rate,
        "average_offer_value": int(avg_offer_value),
        "joining_rate": joining_rate,
        "pending_offers": int(pending),
        "rejected_offers": int(rejected),
        "completed_esign_pct": completed_esign_pct,
    }


def compute_funnel_counts(offers: pd.DataFrame) -> dict:
    counts = {stage: int(offers[offers["offer_status"] == stage].shape[0]) for stage in STAGE_ORDER}
    return counts


def calculate_conversion_table(offers: pd.DataFrame) -> pd.DataFrame:
    counts = compute_funnel_counts(offers)
    rows = []
    previous = None
    for stage in STAGE_ORDER:
        value = counts.get(stage, 0)
        conversion = safe_percent(value, max(previous, 1)) if previous is not None else 100.0
        drop = safe_percent(max(previous - value, 0), max(previous, 1)) if previous is not None else 0.0
        rows.append({
            "Stage": stage,
            "Count": value,
            "Conversion %": conversion,
            "Drop %": drop,
        })
        previous = value
    return pd.DataFrame(rows)


def offer_performance_summary(offers: pd.DataFrame, group_by: str) -> pd.DataFrame:
    valid = offers.copy()
    return valid.groupby(group_by)["offer_id"].count().reset_index(name="offer_count").sort_values("offer_count", ascending=False)


def monthly_offer_trend(offers: pd.DataFrame) -> pd.DataFrame:
    df = offers.copy()
    df["offer_date"] = pd.to_datetime(df["offer_date"], errors="coerce")
    df = df.dropna(subset=["offer_date"])
    df["month"] = df["offer_date"].dt.to_period("M").dt.to_timestamp()
    return df.groupby("month")["offer_id"].count().reset_index(name="offers")


def offer_value_summary(offers: pd.DataFrame) -> dict:
    salary_series = pd.to_numeric(offers["salary"], errors="coerce")
    positive = salary_series[salary_series > 0]
    return {
        "highest": int(positive.max() or 0),
        "lowest": int(positive.min() or 0),
        "average": int(round(positive.mean() or 0, 0)),
        "median": int(round(positive.median() or 0, 0)),
    }


def esign_metrics(esign: pd.DataFrame) -> dict:
    count_total = len(esign)
    status_counts = esign["esign_status"].value_counts(dropna=False).to_dict()
    average_duration = round(pd.to_numeric(esign["signing_duration_hours"], errors="coerce").dropna().mean() or 0, 1)
    return {
        "total_esign_records": int(count_total),
        "status_counts": status_counts,
        "average_signing_time": average_duration,
    }


def candidate_experience_breakdown(candidates: pd.DataFrame) -> pd.DataFrame:
    df = candidates.copy()
    bins = [0, 2, 5, 8, 12, 20]
    labels = ["0-2", "3-5", "6-8", "9-12", "13+"]
    df["experience_bucket"] = pd.cut(df["experience_years"], bins=bins, labels=labels, right=False)
    return df.groupby("experience_bucket")["candidate_id"].count().reset_index(name="count")
