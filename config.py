"""Central place for paths, thresholds and settings."""
RAW_ADMISSIONS = "data/raw/admissions.csv"
RAW_REPORTED_KPIS = "data/raw/monthly_reported_kpis.csv"
CLEAN_ADMISSIONS = "data/processed/admissions_clean.csv"
QUARANTINE = "data/processed/quarantined_records.csv"
CHART_DIR = "outputs/charts"
TABLE_DIR = "outputs/tables"

AS_OF_DATE = "2026-12-01"        # audit reference date
MAX_ENTRY_LAG_DAYS = 7           # timeliness rule
VALID_AGE_RANGE = (0, 110)
KPI_VARIANCE_THRESHOLD_PCT = 2.0 # reported vs recomputed
VALID_GENDERS = ["Male", "Female"]
