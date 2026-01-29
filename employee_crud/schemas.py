from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    name: str
    address: str
    salary: float
    age: int
