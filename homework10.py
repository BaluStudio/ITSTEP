import sqlite3

connection = sqlite3.connect('itstephomework_DB.sl3', 5)
cur = connection.cursor()
# cur.execute('ALTER TABLE homework_table ADD COLUMN color TEXT')
# cur.execute("INSERT INTO homework_table (name) VALUES ('Orange');")
# cur.execute("UPDATE homework_table SET color = ? WHERE name = ?",("red", "Apple"))
cur.execute("UPDATE homework_table SET color = ? WHERE name = ?",("yellow", "Banana"))
cur.execute("UPDATE homework_table SET color = ? WHERE name = ?",("orange", "Orange"))
cur.execute("UPDATE homework_table SET color = ? WHERE name = ?",("green", "Apple"))
connection.commit()
cur.execute("SELECT name, color FROM homework_table WHERE color = ?", ("yellow", ))
yellowFruits = cur.fetchall()
for name, color in yellowFruits:
    print(name, color)

cur.execute("SELECT name, color FROM homework_table")
basketFruits = cur.fetchall()

for name, color in basketFruits:
    print(name, color)
print(connection)
print(cur)
connection.close()