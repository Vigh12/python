import mysql.connector
from mysql.connector import Error

try:
    connection= mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "root",
        database = "employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()
        # # insert_query="""Insert into employees(FirstName,LastName,Email,Salary,Gender,DepartmentID) 
        # # VALUES('Virat','Kohli','viratkohli@gmail.com',2000000,'M',1)"""
        # # cursor.execute(insert_query)
        # # connection.commit()
        # insert_query="""Insert into departments(DepartmentID,DepartmentName,Location) 
        #  VALUES(%s,%s,%s)"""
        # # values=[
        #     ("12","Vinay","Banglore"),
        #     ("13","Vikrant","Pune"),
        #     ("14","Vivek","Mumbai")

        # ]
        # cursor.executemany(insert_query,values)
        # connection.commit()

        # query4 = "UPDATE  employees SET LastName = 'Sharma' Where FirstName = 'Virat'"
        # cursor.execute(query4)
        #  query4 = "UPDATE  employees SET LastName = 'Sharma' Where FirstName = 'Virat'"
        # # cursor.execute(query4)
        # query6 = "DELETE FROM  employees Where FirstName = 'Virat'"
        # cursor.execute(query6)
        # connection.commit()

        # cursor.execute("SELECT * FROM departments ")
        # myresult= cursor.fetchall()
        # for data in myresult:
        #     print(data)
        # cursor.execute("SELECT * FROM departments Where Location='Mumbai'")
        # myresult= cursor.fetchall()
        # for data in myresult:
        #     print(data)
        # cursor.execute("SELECT * FROM employees ORDER BY FirstName,LastName")
        # myresult= cursor.fetchall()
        # for data in myresult:
        # print(data)
        # cursor.execute("""select e.FirstName,ep.EmployeeID
        #                     from employees e
        #                     inner join employee_project ep
        #                     on e.EmployeeID = ep.EmployeeID""")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)



 
except Error as e :
    print(f"Error occured - {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()