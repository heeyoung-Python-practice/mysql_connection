import mysql.connector

with mysql.connector.connect(
    host = "localhost",         # MySQL 서버 주소
    user = "root",              # 사용자이름
    password = "1234",          # 비밀번호
    database = "python_test"    # 사용할 데이터베이스
) as connection:
    with connection.cursor() as cursor:
        cursor.execute("select * from users")
        for row in cursor.fetchall():
            print(row)
