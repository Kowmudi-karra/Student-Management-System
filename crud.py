from sqlalchemy.orm import Session
from models import Student


# CREATE
def create_student(db: Session, student):
    db_student = Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


# READ ALL
def get_students(db: Session):
    return db.query(Student).all()


# READ ONE
def get_student(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()


# UPDATE
def update_student(db: Session, student_id: int, student):
    db_student = db.query(Student).filter(Student.id == student_id).first()

    if not db_student:
        return {"error": "Student not found"}

    update_data = student.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_student, key, value)

    db.commit()
    db.refresh(db_student)
    return db_student


# DELETE
def delete_student(db: Session, student_id: int):
    db_student = db.query(Student).filter(Student.id == student_id).first()

    if not db_student:
        return {"error": "Student not found"}

    db.delete(db_student)
    db.commit()
    return {"message": "Deleted successfully"}