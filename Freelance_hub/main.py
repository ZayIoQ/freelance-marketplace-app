from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from typing import Annotated
from pydantic import BaseModel, Field
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, session_local
import models, schemas
from authx import AuthX, AuthXConfig
import hashlib

load_dotenv()
models.Base.metadata.create_all(bind=engine)
app = FastAPI()



origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


auth_config = AuthXConfig()
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")
auth_config.JWT_SECRET_KEY = JWT_SECRET_KEY
auth_config.JWT_ACCESS_COOKIE_NAME = os.getenv("JWT_COOKIE_NAME")
auth_config.JWT_TOKEN_LOCATION = ["headers"]

security = AuthX(config=auth_config)
class UserLoginSchema(BaseModel):
    username: Annotated[str, Field(..., example="qwerty1234", min_length=3, max_length=16)]
    password: Annotated[str, Field(..., example="qwerty1234", min_length=5, max_length=16)]

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()



def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

@app.post("/register")
async def register(creds: UserLoginSchema, db: Session = Depends(get_db)):

    existing_user = db.query(models.User).filter(models.User.username == creds.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")


    new_user = models.User(
        username=creds.username,
        password=hash_password(creds.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "Success! User created."}

@app.post("/login")
async def login(creds: UserLoginSchema, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(models.User.username == creds.username).first()


    if not user or user.password != hash_password(creds.password):
        raise HTTPException(status_code=401, detail="Неверный логин или пароль")

    token = security.create_access_token(uid=str(user.id))
    return {"access_token": token, "token_type": "bearer"}

@app.get("/protected", dependencies=[Depends(security.access_token_required)])
def protected():
    return {"data": "TOP SECRET"}






@app.get("/")
def read_root():
    return {"status": "Freelance Hub API is running"}

@app.get("/items")
async def get_items(db: Session = Depends(get_db)):
    items = db.query(models.ItemModel).all()
    return {"items": items}

@app.post("/items", response_model=schemas.ItemResponse)
async def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    new_item = models.ItemModel(**item.model_dump())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


@app.delete("/items/{item_id}", response_model=schemas.ItemResponse)
async def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.ItemModel).filter(models.ItemModel.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(item)
    db.commit()
    return {"message": f"Item {item_id} deleted successfully"}


@app.put("/items/{item_id}", response_model=schemas.ItemResponse)
async def update_item(item_id: int, item_data: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(models.ItemModel).filter(models.ItemModel.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    for key, value in item_data.model_dump().items():
        setattr(db_item, key, value)

    db.commit()
    db.refresh(db_item)
    return db_item
