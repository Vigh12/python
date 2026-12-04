import mysql.connector
from mysql.connector import Error


try:
    create=mysql.connector.connect (
        host = "localhost",
        user = "root",
        password="root"

    )
    if create.is_connected():

        cur=create.cursor()
        create_query=("CREATE DATABASE IF NOT EXISTS APP_STORE")
        cur.execute(create_query)
        create.commit()


except Error as e :
    print(f"Error occured - {e}")

finally:
    if 'connection' in locals() and create.is_connected():
        cur.close()
        create.close()



    
