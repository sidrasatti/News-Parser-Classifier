import sqlite3


# ==============================
# 1. DATABASE CONNECTION
# ==============================

connection = sqlite3.connect("news.db")

cursor = connection.cursor()


# ==============================
# 2. CREATE NEWS TABLE
# ==============================

cursor.execute("""
CREATE TABLE IF NOT EXISTS news (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    headline TEXT,

    url TEXT,

    source TEXT,

    published_date TEXT,

    scraped_at TEXT,

    category TEXT

)
""")


# ==============================
# 3. SAVE CHANGES
# ==============================

connection.commit()


# ==============================
# 4. CLOSE DATABASE
# ==============================

connection.close()


# ==============================
# 5. SUCCESS MESSAGE
# ==============================

print("Database connected successfully!")
print("News table created successfully!")