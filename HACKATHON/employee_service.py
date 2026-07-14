from sqlalchemy.orm import Session 
from models import EmployeeStore 
from schemas import EmployCreate 

def get_all(db: Session): 
    return db.query(EmployeeStore).all() 
def get_by_id(db: Session, employ_id:int): 
    return db.query(EmployeeStore).filter(EmployeeStore.id == employ_id).first()
def add_employ(db: Session, EmployData:EmployCreate): 
    db_employ = EmployeeStore(
        full_name = EmployData.full_name,
        department = EmployData.department,
        position = EmployData.position,
        salary = EmployData.salary
    )
    db.add(db_employ)
    db.commit()
    db.refresh(db_employ)
    return db_employ
def update_employ(db:Session, Employ: EmployeeStore, EmployData:EmployCreate):
    Employ.full_name = EmployData.full_name
    Employ.department = EmployData.department
    Employ.position = EmployData.position
    Employ.salary = EmployData.salary 

    db.commit()
    db.refresh(Employ)
    return Employ 
def delete_employ(db:Session, Employ: EmployeeStore): 
    db.delete(Employ) 
    db.commit()
    return True 
