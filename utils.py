"""Helper functions shared across the project."""
import pandas as pd


def pct(part, whole, digits=2):
    return round(part / whole * 100, digits) if whole else 0.0


def load_raw(path="data/raw/admissions.csv"):
    return pd.read_csv(path, dtype={"phone": str},
                       parse_dates=["admission_date", "discharge_date", "entry_date"])


def load_clean(path="data/processed/admissions_clean.csv"):
    return pd.read_csv(path, dtype={"phone": str},
                       parse_dates=["admission_date", "discharge_date", "entry_date"])
