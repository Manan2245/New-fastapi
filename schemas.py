from pydantic import BaseModel


class MyDataCreate(BaseModel):
    name: str


class MyDataRead(BaseModel):
    id: int
    name: str
    
    class Config:
        from_attributes = True
