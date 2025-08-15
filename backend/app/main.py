from fastapi  import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, database
from pydantic import BaseModel

app = FastAPI()

database.init_db()


def get_db():
    db = database.Sessionlocal()
    try:
        yield db
    finally:
        db.close()

class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str
    password: str

@app.post("/users/")

def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    fake_hashed_password = user.password + "notreallyhashed"
    new_user = models.User(
        user = user.username,
        email = user.email,
        full_name = user.full_name,
        hased_password = fake_hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"id": new_user.id, "username": new_user.username}

@app.get("/")
def read_root():
    return {"message": "Workout  AI backend is running"}