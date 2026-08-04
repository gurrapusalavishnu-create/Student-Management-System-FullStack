from pydantic import BaseModel

# Data received when creating or updating a student
class StudentCreate(BaseModel):
    name: str
    age: int
    course: str

# Data returned by the API
class Student(StudentCreate):
    id: int

    class Config:
        from_attributes = True
# User Signup
class UserCreate(BaseModel):
    username: str
    password: str


# User Response
class User(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True 
class UserLogin(BaseModel):
    username: str
    password: str               