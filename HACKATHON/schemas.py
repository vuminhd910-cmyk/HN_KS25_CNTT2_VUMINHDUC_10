from pydantic import BaseModel, Field 

class EmployCreate(BaseModel): 
    full_name: str = Field(...,min_length=1, description="Tên nhân viên")
    department: str = Field(...,min_length=1, description="Tên phòng ban")
    position: str = Field(..., min_length=1, description="Tên chức vụ")
    salary: float = Field(..., gt=0, desciption="Lương của nhân viên") 

class EmployRespone(BaseModel): 
    id: int 
    full_name: str
    department: str 
    position: str 
    salary: float 