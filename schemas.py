from pydantic import BaseModel, EmailStr


# =========================
# USER SCHEMAS (AUTH)
# =========================

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# =========================
# STUDENT BASE
# =========================

class StudentBase(BaseModel):
    name: str
    age: int
    email: EmailStr
    course: str


# =========================
# CREATE STUDENT
# =========================

class StudentCreate(StudentBase):
    pass


# =========================
# UPDATE STUDENT
# =========================

class StudentUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    email: EmailStr | None = None
    course: str | None = None


# =========================
# RESPONSE SCHEMA
# =========================

class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True