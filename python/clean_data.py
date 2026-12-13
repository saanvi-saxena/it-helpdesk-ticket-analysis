
import pandas as pd
from pathlib import Path

# File locations
RAW_FILE = Path("data/raw/helpdesk_tickets.csv")
CLEAN_FOLDER = Path("data/clean")
CLEAN_FILE = CLEAN_FOLDER / "helpdesk_tickets_cleaned.csv"
LOG_FILE = Path("reports/data_quality_log.csv")

CLEAN_FOLDER.mkdir(parents=True, exist_ok=True)
Path("reports").mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_FILE)
original_rows = len(df)

log = []

def record_issue(issue, rule, affected):
    log.append({
        "issue": issue,
        "rule_applied": rule,
        "rows_affected": int(affected)
    })

# 1. Remove duplicate ticket IDs, keeping the first record
before = len(df)
df = df.drop_duplicates(subset=["Ticket_ID"], keep="first")
record_issue("Duplicate ticket IDs", "Kept the first record for each Ticket_ID", before - len(df))

# 2. Fill missing department values
mask = df["Department"].isna()
count = mask.sum()
df.loc[mask, "Department"] = "Unknown"
record_issue("Missing departments", "Replaced missing values with Unknown", count)

# 3. Fill missing region values
mask = df["Region"].isna()
count = mask.sum()
df.loc[mask, "Region"] = "Unknown"
record_issue("Missing regions", "Replaced missing values with Unknown", count)

# 4. Standardize issue category text
old = df["Issue_Category"].copy()
df["Issue_Category"] = df["Issue_Category"].astype(str).str.strip().str.title()
record_issue(
    "Inconsistent category text",
    "Removed extra spaces and standardized capitalization",
    (old != df["Issue_Category"]).sum()
)

# 5. Replace invalid priority values
valid_priorities = ["Low", "Medium", "High", "Critical"]
mask = ~df["Priority"].isin(valid_priorities)
count = mask.sum()
df.loc[mask, "Priority"] = "Medium"
record_issue("Invalid priority", "Replaced invalid priorities with Medium", count)

# 6. Replace invalid satisfaction ratings with missing values
mask = ~df["Satisfaction_Rating"].between(1, 5) & df["Satisfaction_Rating"].notna()
count = mask.sum()
df.loc[mask, "Satisfaction_Rating"] = pd.NA
record_issue("Invalid satisfaction rating", "Set ratings outside 1-5 to missing", count)

# 7. Replace negative resolution hours with missing values
mask = df["Resolution_Hours"] < 0
count = mask.sum()
df.loc[mask, "Resolution_Hours"] = pd.NA
record_issue("Negative resolution time", "Set negative resolution hours to missing", count)

# 8. Convert date columns
df["Created_At"] = pd.to_datetime(df["Created_At"], errors="coerce")
df["Resolved_At"] = pd.to_datetime(df["Resolved_At"], errors="coerce")

# 9. Save cleaned dataset and quality log
df.to_csv(CLEAN_FILE, index=False)
pd.DataFrame(log).to_csv(LOG_FILE, index=False)

print("DATA CLEANING COMPLETED")
print("-----------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nData quality log:")
print(pd.DataFrame(log).to_string(index=False))
print("\nSaved:", CLEAN_FILE)
print("Saved:", LOG_FILE)
