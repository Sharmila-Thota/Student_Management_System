from sqlalchemy.orm import Session
from models import Student
from schema import Create_Student, Update_Student

# CREATE STUDENT
def create_student(db: Session, student_data: Create_Student):

    existing_student = db.query(Student).filter( Student.email == student_data.email).first()
    if existing_student:
        return None
    new_student = Student(
        name=student_data.name,
        email=student_data.email,
        age=student_data.age,
        phone=student_data.phone
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# GET ALL STUDENTS
def get_students(db: Session):

    students = db.query(Student).all()
    return students


# GET STUDENT BY ID
def get_student_by_id(db: Session, student_id: int):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    return student


# UPDATE STUDENT
def update_student(db: Session, student_id: int, student_data: Update_Student):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        return None

    student.name = student_data.name
    student.email = student_data.email
    student.age = student_data.age
    student.phone = student_data.phone

    db.commit()
    db.refresh(student)

    return student


# DELETE STUDENT
def delete_student(db: Session, student_id: int):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        return None

    db.delete(student)
    db.commit()

    return student