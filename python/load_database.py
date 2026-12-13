
import sqlite3
import pandas as pd
from pathlib import Path

CLEAN_FILE = Path("data/clean/helpdesk_tickets_cleaned.csv")
SCHEMA_FILE = Path("sql/schema.sql")
QUERY_FILE = Path("sql/queries.sql")
DB_FILE = Path("sql/helpdesk.db")

Path("reports").mkdir(exist_ok=True)

# Read cleaned data
df = pd.read_csv(CLEAN_FILE)

# Create database and table
connection = sqlite3.connect(DB_FILE)

connection.execute("DROP TABLE IF EXISTS Tickets")

with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
    connection.executescript(file.read())

# Load cleaned data
df.to_sql("Tickets", connection, if_exists="append", index=False)

# Read and execute all SQL queries
with open(QUERY_FILE, "r", encoding="utf-8") as file:
    sql_text = file.read()

# Split queries using semicolons
queries = [
    query.strip()
    for query in sql_text.split(";")
    if query.strip()
]

for number, query in enumerate(queries, start=1):
    result = pd.read_sql_query(query, connection)

    output = Path(f"reports/sql_query_{number}.csv")
    result.to_csv(output, index=False)

    print(f"Query {number} completed: {output}")

# Verify database count
database_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM Tickets",
    connection
).iloc[0, 0]

print("\nDATABASE LOADING COMPLETED")
print("CSV rows:", len(df))
print("Database rows:", database_count)

connection.close()

