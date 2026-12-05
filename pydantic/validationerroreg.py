from pydantic import BaseModel,ValidationError
class User(BaseModel):
    id : str
    name:str
    is_active:bool=True

user= User(id="101",name="Vigh")
print(user.id)
print(user.is_active)
try:
    User(id="abc",name="neha")
except ValidationError as e:
    print(e)