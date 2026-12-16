from django.test import TestCase

# Create your tests here.
from .models import Employee

class EmployeeModelTest(TestCase):
    def setUp(self):
        self.employee = Employee.objects.create(
            name = 'kartik',
            email = 'k@gmail.com',
            department = 'AIML',
            salary = 50000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name,"")

    def test_employee_email(self):
        self.assertEqual(self.employee.email,"k@gmail.com")

    def test_employee_salary(self):
        self.assertEqual(float(self.employee.salary),50000)

    def test_employee_department(self):
        self.assertEqual(self.employee.department,"AIML")

    def test_employee_representation(self):
        self.assertEqual(str(self.employee),"kartik")
