from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models
import schemas
import crud
import auth

from database import engine, SessionLocal, Base

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(title="Student Management API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create Student
@app.post("/students", status_code=201)
def create_student(
    student: schemas.StudentCreate,
    username: str = Depends(auth.verify_token),
    db: Session = Depends(get_db)
):
    return crud.create_student(db, student)
#Get All Students
@app.get("/students")
def get_all_students(
    username: str = Depends(auth.verify_token),
    db: Session = Depends(get_db)
):
    return crud.get_students(db)

# Get Student by ID
@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    username: str = Depends(auth.verify_token),
    db: Session = Depends(get_db)
):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

# Update Student
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: schemas.StudentCreate,
    username: str = Depends(auth.verify_token),
    db: Session = Depends(get_db)
):
    updated_student = crud.update_student(db, student_id, student)

    if not updated_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return updated_student

# Delete Student
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    username: str = Depends(auth.verify_token),
    db: Session = Depends(get_db)
):
    deleted_student = crud.delete_student(db, student_id)

    if not deleted_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }
# Signup
@app.post("/signup")
def signup(user: schemas.UserCreate,
           db: Session = Depends(get_db)):

    new_user = crud.create_user(db, user)

    if not new_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    return {
        "message": "User registered successfully"
    }
@app.post("/login")
def login(user: schemas.UserLogin,
          db: Session = Depends(get_db)):

    db_user = crud.authenticate_user(db, user)

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = auth.create_access_token(
        {"sub": db_user.username}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
