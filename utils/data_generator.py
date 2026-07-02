import random
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
import pandas as pd

COMPANIES = [
    "Acme Technologies", "Bridgewater Systems", "Crestpoint Health", "Delta Dynamics",
    "Elementa Finance", "Fusion Retail", "GlobalNext Energy", "Horizon Logistics",
    "InfraCore Solutions", "JadeWave Media", "Keyframe Security", "Luna AI",
    "Mosaic Analytics", "Nexus Manufacturing", "Orion Consulting", "Pioneer Networks",
    "Quantum Consumer", "Radiant Pharma", "Summit Education", "Vertex Mobility"
]

DEPARTMENTS = [
    "Engineering", "Human Resources", "Finance", "Sales", "Marketing", "Customer Success",
    "Operations", "Legal", "Product", "Design", "Analytics", "IT"
]

LOCATIONS = [
    "New York", "San Francisco", "Chicago", "Austin", "Seattle", "Boston",
    "Denver", "Atlanta", "Houston", "Los Angeles", "Toronto", "London"
]

RECRUITERS = [
    "Alicia Price", "Brian Tan", "Carmen Silva", "David Morgan", "Ella Roberts", "Felix Hart",
    "Grace Moran", "Hannah Lee", "Isaac Turner", "Jasmine Patel", "Kyle Nguyen", "Lena Brooks",
    "Mason Clark", "Nina Shah", "Omar Khan", "Priya Rao", "Quinn Foster", "Riley Wells",
    "Sophia Kim", "Trevor Young", "Uma Das", "Victor Allen", "Wendy Chen", "Xavier King",
    "Yara Gomez", "Zane Mitchell", "Ariana Cruz", "Blake Carter", "Carla Morgan", "Derek Fox",
    "Elena White", "Fernando Silva", "Gabriela Ortiz", "Hector James", "Ivy Saunders", "Jordan Adams",
    "Kira Patel", "Leo Brown", "Mila Evans", "Noah Thompson", "Olivia Reed", "Parker Garcia",
    "Reina Brooks", "Samuel Price", "Talia Knight", "Ulysses Grant", "Vanessa Shaw", "Willis Park",
    "Xena Winters", "Yusuf Khan"
]

ROLES = [
    "Data Analyst", "Software Engineer", "Product Manager", "Recruiter", "HR Business Partner",
    "Sales Executive", "Marketing Specialist", "Customer Success Manager", "Operations Lead",
    "Finance Analyst", "UX Designer", "Security Engineer", "DevOps Engineer", "Business Analyst"
]

GENDERS = ["Male", "Female", "Non-Binary"]
EDUCATIONS = ["Bachelors", "Masters", "MBA", "PhD"]
OFFER_STATUSES = [
    "Generated", "Sent", "Opened", "E-sign Started", "E-sign Completed",
    "Accepted", "Joined", "Rejected", "Expired", "Cancelled", "Pending"
]
ESIGN_STATUSES = ["Pending", "Completed", "Rejected", "Expired", "Cancelled"]
DOCUMENT_TYPES = ["Offer Letter", "Employment Contract", "Policy Acknowledgment"]

def _random_date(start: datetime, end: datetime) -> datetime:
    delta = end - start
    return start + timedelta(days=random.randint(0, max(delta.days, 0)))


def _salary_by_experience(experience: int, location: str) -> int:
    location_multiplier = {
        "New York": 1.22,
        "San Francisco": 1.28,
        "Seattle": 1.14,
        "Boston": 1.10,
        "London": 1.18,
        "Toronto": 1.08,
    }.get(location, 1.0)
    base = 45000 + experience * 2800
    value = int(round(base * location_multiplier / 100) * 100)
    variation = random.randint(-3000, 3500)
    salary = max(28000, value + variation)
    return salary


def _random_offer_status() -> str:
    return random.choices(
        OFFER_STATUSES,
        weights=[10, 18, 16, 15, 10, 10, 6, 6, 4, 3, 2],
        k=1
    )[0]


def _random_esign_status(offer_status: str) -> str:
    if offer_status in ["E-sign Completed", "Accepted", "Joined"]:
        return random.choices(["Completed", "Pending", "Rejected"], weights=[85, 10, 5], k=1)[0]
    if offer_status == "Rejected":
        return random.choice(["Rejected", "Expired"])
    if offer_status == "Expired":
        return "Expired"
    if offer_status == "Cancelled":
        return "Cancelled"
    return random.choices(["Pending", "Completed", "Expired"], weights=[70, 20, 10], k=1)[0]


def generate_candidates(count: int = 20000) -> pd.DataFrame:
    first_names = [
        "Avery", "Blake", "Casey", "Drew", "Emerson", "Finley", "Grey", "Harper",
        "Jordan", "Kai", "Logan", "Morgan", "Noah", "Parker", "Quinn", "Reese",
        "Sawyer", "Taylor", "Val", "Winter"
    ]
    last_names = [
        "Adams", "Bailey", "Campbell", "Diaz", "Evans", "Foster", "Garcia", "Hayes",
        "Ibrahim", "Jackson", "Khan", "Lopez", "Mitchell", "Nguyen", "Olsen", "Patel",
        "Quinn", "Reed", "Shaw", "Turner"
    ]

    rows = []
    today = datetime.today()
    start_date = today - timedelta(days=720)
    for i in range(1, count + 1):
        first = random.choice(first_names)
        last = random.choice(last_names)
        gender = random.choice(GENDERS)
        experience = random.randint(0, 15)
        department = random.choice(DEPARTMENTS)
        location = random.choice(LOCATIONS)
        recruiter = random.choice(RECRUITERS)
        company = random.choice(COMPANIES)
        role = random.choice(ROLES)
        education = random.choice(EDUCATIONS)
        application_date = _random_date(start_date, today)
        interview_date = application_date + timedelta(days=random.randint(3, 21))

        rows.append({
            "candidate_id": f"CAND{100000 + i}",
            "first_name": first,
            "last_name": last,
            "full_name": f"{first} {last}",
            "gender": gender,
            "experience_years": experience,
            "department": department,
            "location": location,
            "recruiter": recruiter,
            "company": company,
            "role": role,
            "education": education,
            "application_date": application_date.strftime("%Y-%m-%d"),
            "interview_date": interview_date.strftime("%Y-%m-%d"),
        })

    return pd.DataFrame(rows)


def generate_offers(candidates: pd.DataFrame, count: int = 15000) -> pd.DataFrame:
    rows = []
    today = datetime.today()
    for i in range(1, count + 1):
        candidate_sample = candidates.sample(n=1, replace=True).iloc[0]
        offer_date = datetime.strptime(candidate_sample["interview_date"], "%Y-%m-%d") + timedelta(days=random.randint(1, 14))
        status = _random_offer_status()
        salary = _salary_by_experience(candidate_sample["experience_years"], candidate_sample["location"])
        joining_date = None
        if status in ["Accepted", "Joined"]:
            join_offset = random.randint(7, 65)
            joining_date = offer_date + timedelta(days=join_offset)
            if random.random() < 0.06:
                joining_date = offer_date + timedelta(days=365 + random.randint(1, 120))
        if random.random() < 0.004:
            salary = -abs(salary)
        if random.random() < 0.005:
            salary = None
        if random.random() < 0.003:
            status = "Status Pending"
        if random.random() < 0.003:
            candidate_id = None
        else:
            candidate_id = candidate_sample["candidate_id"]

        joining_date_str = joining_date.strftime("%Y-%m-%d") if joining_date else ""
        if random.random() < 0.003 and joining_date_str:
            joining_date_str = "2099-12-31"

        rows.append({
            "offer_id": f"OFF{100000 + i}",
            "candidate_id": candidate_id,
            "company": candidate_sample["company"],
            "role": candidate_sample["role"],
            "department": candidate_sample["department"],
            "recruiter": candidate_sample["recruiter"],
            "location": candidate_sample["location"],
            "offer_date": offer_date.strftime("%Y-%m-%d"),
            "salary": salary,
            "offer_status": status,
            "joining_date": joining_date_str,
            "offer_type": random.choice(["Full-Time", "Contract", "Internship", "Part-Time"]),
        })

    offers_df = pd.DataFrame(rows)
    duplicate_rows = offers_df.sample(n=10, random_state=42)
    offers_df = pd.concat([offers_df, duplicate_rows], ignore_index=True)
    offers_df = offers_df.sample(frac=1, random_state=42).reset_index(drop=True)

    return offers_df


def generate_esign(offers: pd.DataFrame, count: int = 15000) -> pd.DataFrame:
    rows = []
    upper = min(count, len(offers))
    for i, offer_row in offers.sample(n=upper, replace=False, random_state=11).iterrows():
        offer_date = pd.to_datetime(offer_row["offer_date"], errors="coerce")
        if pd.isna(offer_date):
            esign_start = datetime.today() - timedelta(days=random.randint(1, 45))
        else:
            esign_start = offer_date + timedelta(days=random.randint(0, 9))
        esign_completed = None
        status = _random_esign_status(offer_row["offer_status"])
        if status == "Completed":
            esign_completed = esign_start + timedelta(hours=random.randint(1, 84))
        if random.random() < 0.003:
            status = "Invalid"
        if random.random() < 0.004:
            esign_start = "2024-13-01"

        esign_start_value = esign_start if isinstance(esign_start, str) else esign_start.strftime("%Y-%m-%d %H:%M")
        signing_duration = None
        if isinstance(esign_start, datetime) and esign_completed is not None:
            signing_duration = round((esign_completed - esign_start).total_seconds() / 3600, 2)

        rows.append({
            "esign_id": f"ESIGN{200000 + i}",
            "offer_id": offer_row["offer_id"],
            "candidate_id": offer_row["candidate_id"],
            "esign_status": status,
            "document_type": random.choice(DOCUMENT_TYPES),
            "esign_start": esign_start_value,
            "esign_completed": (esign_completed.strftime("%Y-%m-%d %H:%M") if esign_completed else ""),
            "signing_duration_hours": signing_duration,
        })

    esign_df = pd.DataFrame(rows)
    return esign_df


def generate_datasets(data_dir: str = "data", n_candidates: int = 20000, n_offers: int = 15000, n_esign: int = 15000):
    target = Path(data_dir)
    target.mkdir(parents=True, exist_ok=True)
    candidates = generate_candidates(n_candidates)
    offers = generate_offers(candidates, n_offers)
    esign = generate_esign(offers, n_esign)

    candidates.to_csv(target / "candidate.csv", index=False)
    offers.to_csv(target / "offers.csv", index=False)
    esign.to_csv(target / "esign.csv", index=False)
    return candidates, offers, esign


def _file_is_empty(path: Path) -> bool:
    return not path.exists() or path.stat().st_size == 0


def load_or_generate_data(data_dir: str = "data", force: bool = False):
    target = Path(data_dir)
    candidate_path = target / "candidate.csv"
    offers_path = target / "offers.csv"
    esign_path = target / "esign.csv"

    if force or _file_is_empty(candidate_path) or _file_is_empty(offers_path) or _file_is_empty(esign_path):
        return generate_datasets(data_dir=data_dir)

    try:
        candidates = pd.read_csv(candidate_path)
        offers = pd.read_csv(offers_path)
        esign = pd.read_csv(esign_path)
        if candidates.empty or offers.empty or esign.empty:
            raise ValueError("Empty dataset detected")
    except Exception:
        candidates, offers, esign = generate_datasets(data_dir=data_dir)

    return candidates, offers, esign
