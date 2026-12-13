
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from pathlib import Path

np.random.seed(42)
random.seed(42)

TOTAL_TICKETS = 5000

departments = [
    "HR", "Finance", "Marketing", "Sales",
    "Engineering", "Operations", "Administration"
]

regions = ["North", "South", "East", "West"]

priorities = ["Low", "Medium", "High", "Critical"]

categories = [
    "Hardware", "Software", "Network",
    "Access/Login", "Email", "Other"
]

teams = [
    "IT Support", "Network Team",
    "Hardware Team", "Software Team"
]

sla_mapping = {
    "Critical": 4,
    "High": 8,
    "Medium": 24,
    "Low": 48
}

records = []

start_date = datetime(2026, 1, 1)
end_date = datetime(2026, 10, 31)

date_range_days = (end_date - start_date).days

for i in range(1, TOTAL_TICKETS + 1):

    created_at = start_date + timedelta(
        days=random.randint(0, date_range_days),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )

    department = random.choice(departments)
    region = random.choice(regions)
    priority = random.choice(priorities)
    category = random.choice(categories)
    team = random.choice(teams)

    sla_hours = sla_mapping[priority]

    status = random.choices(
        ["Resolved", "Pending", "Open"],
        weights=[75, 15, 10],
        k=1
    )[0]

    if status == "Resolved":

        resolution_hours = round(
            np.random.exponential(
                scale=sla_hours * 0.8
            ),
            2
        )

        resolved_at = created_at + timedelta(
            hours=resolution_hours
        )

        sla_status = (
            "Met"
            if resolution_hours <= sla_hours
            else "Breached"
        )

        satisfaction = random.randint(1, 5)

    else:

        resolution_hours = np.nan
        resolved_at = pd.NaT
        sla_status = "Pending"
        satisfaction = np.nan

    records.append({
        "Ticket_ID": f"TKT{i:05d}",
        "Created_At": created_at,
        "Resolved_At": resolved_at,
        "Department": department,
        "Region": region,
        "Priority": priority,
        "Issue_Category": category,
        "Assigned_Team": team,
        "Status": status,
        "Resolution_Hours": resolution_hours,
        "SLA_Hours": sla_hours,
        "SLA_Status": sla_status,
        "Satisfaction_Rating": satisfaction
    })

df = pd.DataFrame(records)


# Missing department values
df.loc[10:19, "Department"] = np.nan

# Inconsistent category formatting
df.loc[30:39, "Issue_Category"] = " network "

# Missing region values
df.loc[40:44, "Region"] = np.nan

# Invalid priority
df.loc[50, "Priority"] = "Urgent-ish"

# Invalid satisfaction rating
df.loc[60, "Satisfaction_Rating"] = 8

# Negative resolution time
df.loc[70, "Resolution_Hours"] = -5

# Duplicate ticket records
duplicate_records = df.iloc[:10].copy()
df = pd.concat(
    [df, duplicate_records],
    ignore_index=True
)


output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "helpdesk_tickets.csv"

df.to_csv(output_file, index=False)



print("\nDataset generated successfully!")
print("----------------------------------")
print("File:", output_file)
print("Total rows:", len(df))
print("Unique ticket IDs:", df["Ticket_ID"].nunique())
print("Columns:", len(df.columns))

print("\nFirst five records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nPriority distribution:")
print(df["Priority"].value_counts(dropna=False))
