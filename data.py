# import pandas as pd

# df = pd.read_csv('data.csv')

# for x in df.index:
#   if df.loc[x, "Duration"] > 50:
#     df.drop(x, inplace = True)

# #remember to include the 'inplace = True' argument to make the changes in the original DataFrame object instead of returning a copy

# print(df.to_string())
import sqlite3

conn = sqlite3.connect('database1234.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    email TEXT UNIQUE,
    address TEXT UNIQUE
)
''')

# Insert only if email not already there
cursor.execute('''
INSERT OR IGNORE INTO users (name, age, email, address)
VALUES ("Shreeyash", 18, "shreeyash_new@gmail.com", "kirtipur")
''')

# Update age
cursor.execute('UPDATE users SET age = 21 WHERE name = "Shreeyash"')

# Fetch and show all records
for row in cursor.execute("SELECT * FROM users"):
    print(row)

conn.commit()
conn.close()


