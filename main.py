from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models
from database import engine
from routers import auth_router, student_router

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management System",
    version="1.0.0"
)

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- ROUTES ----------------
app.include_router(auth_router.router)
app.include_router(student_router.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API"
    }


