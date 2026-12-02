class employee:
    def __init__(self,name,emp_id,dept):
        self.name=name
        self.emp_id=emp_id
        self.dept=dept
    def display(self):
        print("Name:",self.name)
        print("Emp id is:",self.emp_id)
        print("dept:",self.dept)

class employeemanagementsystem:
    def __init__(self):
        self.employeeList=[]

    def add_employee(self,name,emp_id,dept):
        employee1=employee(name,emp_id,dept)
        self.employeeList.append(employee1)
        return True

    def display_employee(self):
        # if not self.employee:
        #     print("No recors found")
        #     return
        for employee1 in self.employeeList:
            employee1.display()

    def find_employee(self,emp_id):
        for employee1 in self.employeeList:
            if employee1.emp_id == emp_id:
                employee1.display()
                return employee1
        


def main():
    system=employeemanagementsystem()
    system.add_employee("Vighnesh",113,"Marketing")
    system.add_employee("Sonal",115,"Hr")
    employee1=system.find_employee(int(input("Enter the employee id:")))
   # system.display_employee()


if __name__ == "__main__":
    main()