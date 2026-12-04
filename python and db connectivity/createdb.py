import mysql.connector
from mysql.connector import Error


try:
    create=mysql.connector.connect (
        host = "localhost",
        user = "root",
        password="root",
        database="APP_STORE"

    )
    if create.is_connected():

        cur=create.cursor()
        create_query=("CREATE DATABASE IF NOT EXISTS APP_STORE")
        table = ("""CREATE TABLE Departments
(
    DepartmentID INT PRIMARY KEY AUTO_INCREMENT,
    DepartmentName VARCHAR(50) NOT NULL UNIQUE,
    Location VARCHAR(50)
)
        
        
        
        """)
        cur.execute(create_query)
        create.commit()



except Error as e :
    print(f"Error occured - {e}")

finally:
    if 'connection' in locals() and create.is_connected():
        cur.close()
        create.close()



    
