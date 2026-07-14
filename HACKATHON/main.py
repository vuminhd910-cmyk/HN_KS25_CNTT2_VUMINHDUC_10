from fastapi import FastAPI , HTTPException, status, Query, Depends 
from sqlalchemy.orm import Session 
from typing import List 
from schemas import  EmployCreate,EmployRespone 
import employee_service
from database import Base, engine, get_db 

Base.metadata.create_all(bind=engine) 
app = FastAPI() 

@app.get("/")
def check_api(): 
    return{"message": "API vẫn đang hoạt động bình thường"}

@app.get("/employees", status_code=status.HTTP_200_OK, response_model=List[EmployRespone])
def get_all_list(db: Session=Depends(get_db)): 
    return employee_service.get_all(db) 

@app.get("/employess/{employ_id:int}",status_code=status.HTTP_200_OK, response_model= EmployRespone)
def get_detail_list(employ_id:int, db:Session=Depends(get_db)): 
    employee = employee_service.get_by_id(db,employ_id) 
    return employee 

@app.post("/employees", status_code=status.HTTP_201_CREATED, response_model=EmployRespone)
def add_new_employee(EmployData: EmployCreate, db: Session=Depends(get_db)):
    new_employee = employee_service.add_employ(db, EmployData) 
    return new_employee 

@app.put("/employess/{employ_id:int}",response_model=EmployRespone)
def update_employees(employ_id:int, EmployData: EmployCreate, db: Session=Depends(get_db)):
    employee = employee_service.get_by_id(db, employ_id)
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy nhân viên cần cập nhật"
        )
    update_new_employee = employee_service.update_employ(db,employee,EmployData) 
    return update_new_employee 

@app.delete("/employees/{employ_id:int}")
def delete_employee(employ_id:int, db:Session=Depends(get_db)):
    employee = employee_service.get_by_id(db, employ_id)
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy nhân viên cần xóa"
        )
    employee_service.delete_employ(db,employee) 
    return{
        "message":"Đã xóa thành công",
        "data": None
        } 


