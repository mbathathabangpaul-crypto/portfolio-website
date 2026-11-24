import sqlite3

connection = sqlite3.connect("backend/database.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM portfolio_stats")

results = cursor.fetchall()

print("Portfolio Statistics:")
print(results)

connection.close()