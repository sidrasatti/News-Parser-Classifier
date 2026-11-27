import sqlite3


# Connect to database
connection = sqlite3.connect("news.db")

cursor = connection.cursor()


# Get total number of news
cursor.execute("SELECT COUNT(*) FROM news")

total_news = cursor.fetchone()[0]


print("Total news in database:", total_news)


# Show first 5 news
cursor.execute("""
SELECT headline, source, category
FROM news
LIMIT 5
""")

news = cursor.fetchall()


print("\nFirst 5 news:\n")


for item in news:

    print("Headline:", item[0])
    print("Source:", item[1])
    print("Category:", item[2])
    print("------------------------")


# Close database
connection.close()