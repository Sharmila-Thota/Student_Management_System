from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schema import Create_Student, Update_Student, StudentResponse
from services import student_services

router = APIRouter()

@router.post("/", response_model=StudentResponse)
def create_student(student: Create_Student, db: Session = Depends(get_db)):
    return student_services.create_student(db, student)


@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return student_services.get_students(db)


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    return student_services.get_student_by_id(db, student_id)


@router.patch("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student: Update_Student, db: Session = Depends(get_db)):
    return student_services.update_student(db, student_id, student)


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    return student_services.delete_student(db, student_id)