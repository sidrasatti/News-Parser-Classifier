import sqlite3
import pandas as pd


# ==============================
# 1. READ CSV
# ==============================

df = pd.read_csv("data/bbc_news.csv")

print("CSV loaded successfully!")
print("Total news in CSV:", len(df))


# ==============================
# 2. CONNECT TO DATABASE
# ==============================

connection = sqlite3.connect("news.db")

print("Database connected successfully!")


# ==============================
# 3. INSERT DATA
# ==============================

df.to_sql(
    "news",
    connection,
    if_exists="append",
    index=False
)

print("Data inserted successfully!")


# ==============================
# 4. CLOSE DATABASE
# ==============================

connection.close()


# ==============================
# 5. FINAL MESSAGE
# ==============================

print("Total news imported:", len(df))
print("Import completed successfully!")