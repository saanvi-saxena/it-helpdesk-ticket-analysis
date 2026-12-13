
import pandas as pd
import sqlite3
from pathlib import Path

CSV_FILE = "data/clean/helpdesk_tickets_cleaned.csv"
DB_FILE = "sql/helpdesk.db"

df = pd.read_csv(CSV_FILE)
results = []

def run_test(name, condition):
    status = "PASS" if condition else "FAIL"
    results.append({"test_case": name, "result": status})
    print(f"{status}: {name}")

# Test 1: No duplicate ticket IDs
run_test(
    "No duplicate ticket IDs",
    df["Ticket_ID"].is_unique
)

# Test 2: Required fields are not missing
required = [
    "Ticket_ID", "Created_At", "Department",
    "Region", "Priority", "Issue_Category",
    "Assigned_Team", "Status", "SLA_Hours"
]
run_test(
    "No missing required fields",
    not df[required].isnull().any().any()
)

# Test 3: Valid priority values
run_test(
    "Valid priority values",
    df["Priority"].isin(
        ["Low", "Medium", "High", "Critical"]
    ).all()
)

# Test 4: Valid satisfaction ratings
ratings = df["Satisfaction_Rating"].dropna()
run_test(
    "Satisfaction ratings between 1 and 5",
    ratings.between(1, 5).all()
)

# Test 5: No negative resolution hours
hours = df["Resolution_Hours"].dropna()
run_test(
    "No negative resolution hours",
    (hours >= 0).all()
)

# Test 6: Python total equals SQLite total
connection = sqlite3.connect(DB_FILE)
sql_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM Tickets",
    connection
)["total"].iloc[0]
connection.close()

run_test(
    "Python row count equals SQL row count",
    len(df) == sql_count
)

# Save results
Path("reports").mkdir(exist_ok=True)
results_df = pd.DataFrame(results)
results_df.to_csv("reports/test_results.csv", index=False)

print("\nTEST SUMMARY")
print(results_df.to_string(index=False))
print("\nPassed:", (results_df["result"] == "PASS").sum())
print("Failed:", (results_df["result"] == "FAIL").sum())
