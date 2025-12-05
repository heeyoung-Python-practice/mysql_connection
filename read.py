import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="python_test"
)

cursor = connection.cursor()

sql = "SELECT * FROM users"

cursor.execute(sql)
rows = cursor.fetchall()

for row in rows:
    print(row)
cursor.close()
connection.close()