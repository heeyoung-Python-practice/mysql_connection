import mysql.connector
# try catch  사용이 근본
connection = mysql.connector.connect(
    host="localhost",           #server adresss
    user="root",                #user id
    password="1234",            #user password
    database="python_test"      #database name
)


if connection.is_connected():               #
    print("Connected to {database}")
    cursor = connection.cursor()
    sql = "insert into users (name, email) values (%s, %s)"
    values = ("encore", "encore@encore.com")
    cursor.execute(sql, values)
connection.commit()

print(f'{cursor.rowcount} row inserted.')

cursor.close()
connection.close()
