from pydantic import BaseModel,EmailStr
from typing import Optional

class User(BaseModel):
    age:int
    email:EmailStr
    is_active:bool=True
    nickname:Optional[str]=None

#pydantic automatically validates and convert the code

user_data={
    "age":"25", #str get converted to int
    "email":"vigh@gmail.com",
    "is_active":"True"
}
User=User(**user_data)
print(User.age)
print(User.model_dump())
