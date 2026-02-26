from fastapi import Depends, FastAPI, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from config import settings
from database import Base, MyData
from session import engine, get_db


class MyDataCreate(BaseModel):
    name: str


class MyDataRead(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


def create_tables():
    Base.metadata.create_all(bind=engine)


def start_application():
    app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)
    create_tables()
    return app


app = start_application()


@app.post("/data", response_model=MyDataRead, status_code=status.HTTP_201_CREATED)
def create_data(payload: MyDataCreate, db: Session = Depends(get_db)):
    item = MyData(name=payload.name)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item
