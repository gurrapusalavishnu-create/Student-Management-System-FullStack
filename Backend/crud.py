from sqlalchemy.orm import Session
import models
import schemas

# Create a new student
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

# Get all students
def get_students(db: Session):
    return db.query(models.Student).all()

# Get one student by ID
def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

# Update a student
def update_student(db: Session, student_id: int, student: schemas.StudentCreate):
    db_student = get_student(db, student_id)

    if db_student:
        db_student.name = student.name
        db_student.age = student.age
        db_student.course = student.course
        db.commit()
        db.refresh(db_student)

    return db_student

# Delete a student
def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)

    if db_student:
        db.delete(db_student)
        db.commit()

    return db_student
from security import hash_password, verify_password


# Create User
def create_user(db: Session, user: schemas.UserCreate):

    existing_user = db.query(models.User).filter(
        models.User.username == user.username
    ).first()

    if existing_user:
        return None

    db_user = models.User(
        username=user.username,
        password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
def authenticate_user(db: Session, user: schemas.UserLogin):

    db_user = db.query(models.User).filter(
        models.User.username == user.username
    ).first()

    print("Entered Username:", user.username)
    print("Database User:", db_user)

    if not db_user:
        print("User not found")
        return None

    print("Stored Hash:", db_user.password)

    result = verify_password(user.password, db_user.password)
    print("Password Match:", result)

    if not result:
        return None

    return db_user