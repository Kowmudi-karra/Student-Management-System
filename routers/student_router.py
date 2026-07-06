from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

import crud
from database import get_db
from schemas import StudentCreate, StudentUpdate
from auth import verify_token

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ---------------- AUTH ----------------
def get_current_user(token: str = Depends(oauth2_scheme)):
    user = verify_token(token)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    return user


# ---------------- CREATE STUDENT ----------------
@router.post("/")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    return crud.create_student(db, student)


# ---------------- GET ALL STUDENTS ----------------
@router.get("/")
def get_students(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    return crud.get_students(db)


# ---------------- GET STUDENT BY ID ----------------
@router.get("/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# ---------------- UPDATE STUDENT ----------------
@router.put("/{student_id}")
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    updated_student = crud.update_student(db, student_id, student)

    if not updated_student:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_student


# ---------------- DELETE STUDENT ----------------
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    return crud.delete_student(db, student_id)