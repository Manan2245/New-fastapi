from fastapi import Depends, FastAPI, status
from sqlalchemy.orm import Session
from config import settings
from database import Base, MyData
from schemas import MyDataCreate, MyDataRead
from session import engine, get_db


def start_application():
    app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)
    Base.metadata.create_all(bind=engine)
    return app


app = start_application()


@app.post("/data", response_model=MyDataRead, status_code=status.HTTP_201_CREATED)
def create_data(data: MyDataCreate, db: Session = Depends(get_db)):
    item = MyData(name=data.name)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.get("/", response_model=list[MyDataRead], status_code=status.HTTP_200_OK)
def get_data(db: Session = Depends(get_db)):
    all_data = db.query(MyData).all()
    return all_data
