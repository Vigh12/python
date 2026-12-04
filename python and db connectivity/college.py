import mysql.connector
from mysql.connector import Error




try:
    connection= mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            database = "college_db"
        )

    if connection.is_connected():
            cursor = connection.cursor()
            # insert_query= "Insert into department(dept_id,name) VALUES(7,'AIMl')"
            # cursor.execute(insert_query)
            # connection.commit()
            # insert_query= "Insert into department(dept_id,name) VALUES(%s,%s)"
            # values=[
            #      (119,"VLSI"),
            #      (121,"EXTc"),
            #      (134,"Electronic")
            # ]

            # cursor.executemany(insert_query,values)
            # connection.commit()
            # query = "UPDATE  employee SET Salary = 900000000 Where name = 'Vigh'"
            # cursor.execute(query)
            # connection.commit()
            # query5 = "DELETE FROM  employee Where name = 'Vigh'"
            # cursor.execute(query5)
            # connection.commit()
            # cursor.execute("SELECT * FROM department ")
            # myresult= cursor.fetchall()
            # for data in myresult:
            #     print(data)
            # cursor.execute("SELECT * FROM department Where dept_id = 103 ")
            # myresult= cursor.fetchall()
            # for data in myresult:
            #     print(data)
            # cursor.execute("SELECT * FROM department ORDER BY name")
            # myresult= cursor.fetchall()
            # for data in myresult:
            #     print(data)
            cursor.execute("""select e.name,ep.dept_ID
                             from employee e
                           inner join employee_project ep
                           on e.EmployeeID = ep.EmployeeID """)
            myresult= cursor.fetchall()
            for data in myresult:
                print(data)

            


except Error as e :
    print(f"Error occured - {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()


    