import pymysql

# Database connection (same as your other files)
connection = pymysql.connect(
    host='mysql-1176ca5c-anushahalakatti-9bc3.f.aivencloud.com',
    port=17890,
    user='testadmin',
    password='AVNS_55JltEqwrMLvssMME7b',
    database='defaultdb',
    ssl_ca='ca.pem'
)

try:
    with connection.cursor() as cursor:
        # This is your SQL query converted into Python
        sql = "SELECT * FROM User_Db_Table"
        cursor.execute(sql)

        # Fetch all rows from table
        results = cursor.fetchall()

        print("\n--- Registered Users ---")
        for row in results:
            print(row)

finally:
    connection.close()
