from sqlalchemy import Integer,String,Float,Column 
from database import Base 

class EmployeeStore(Base): 
    __tablename__ = "employees" 
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(80), nullable=False)
    department = Column(String(80), nullable=False)
    position = Column(String(80), nullable=False)
    salary = Column(Float, nullable=False)
     