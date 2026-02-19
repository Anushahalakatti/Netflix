import pymysql

connection = pymysql.connect(
    host='mysql-1176ca5c-anushahalakatti-9bc3.f.aivencloud.com',
    port=17890,
    user='testadmin',
    password='AVNS_55JltEqwrMLvssMME7b',
    database='defaultdb',
    ssl_ca='ca.pem'
)

try:
    print("\n--- User Login ---")
    email = input("Enter Email: ")
    password = input("Enter Password: ")

    with connection.cursor() as cursor:
        sql = "SELECT * FROM User_Db_Table WHERE email=%s AND password=%s"
        cursor.execute(sql, (email, password))

        result = cursor.fetchone()

        if result:
            print("✅ Login Successful! Welcome", result[1])
        else:
            print("❌ Invalid Email or Password")

finally:
    connection.close()
