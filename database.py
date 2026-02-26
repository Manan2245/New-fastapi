from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class MyData(Base):
    __tablename__ = "mydata"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
