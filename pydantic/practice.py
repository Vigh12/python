from pydantic import BaseModel, EmailStr, Field
#install pip install 'pydantic[email]' first
class Student(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: float = Field(gt=18,description="Must be greater than Eighteen")
    contact_email: EmailStr


item = Student(name="Vighnesh", age=19, contact_email="vigh@example.com")