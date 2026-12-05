from pydantic import BaseModel, EmailStr, Field


class Student(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: float= Field(gt=18,description="Must be greater than Eighteen")
    contact_email: EmailStr


student_registration = Student(name=input("Enter your name:"), age=int(input("Enter your age:")), contact_email="vigh@example.com")