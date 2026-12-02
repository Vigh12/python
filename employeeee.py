class person:
    def person_info(self,name,age):
        print("Inside person class")
        print("name:",name,"age",age)
class company:
    def company_info(self,company_name,location):
        print("Inside Company Name")
        print("Name:",company_name,"Location",location)

class Employee(person,company):
    def employee_info(self,salary,skill):
        print("Inside employee")
        print("Salary:",salary ,"skill",skill)

vighnesh=Employee()
vighnesh.person_info("Vighnesh",20)
vighnesh.company_info("Accenture","Airoli")
vighnesh.employee_info(50000,"Nothing")
    