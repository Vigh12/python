employees ={"emp_id":101,
            "emp_name":"Vighnesh",
            "emp_salary":10000,
            "emp_dept":" Engineering",
            "emp_experience":2}

employees["emp_jndate"]=2025

print(employees)
department= employees["emp_dept"]
print("emp_dept:",department)
print("Keys:",employees.keys())
print("Values:",employees.values())

for key in employees.keys():
    print(key)

for value in employees.values():
    print(value)