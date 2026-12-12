from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import Student, Course, Enrollment
from schema import Create_Enrollment


def create_enrollment(db: Session, enrollment_data: Create_Enrollment):
    # Check student
    student = db.query(Student).filter(
        Student.id == enrollment_data.student_id
    ).first()

    if not student:
        raise LookupError("Student not found")

    # Check course
    course = db.query(Course).filter(
        Course.id == enrollment_data.course_id
    ).first()

    if not course:
        raise LookupError("Course not found")

    # Check duplicate enrollment
    existing = db.query(Enrollment).filter(
        Enrollment.student_id == enrollment_data.student_id,
        Enrollment.course_id == enrollment_data.course_id
    ).first()

    if existing:
        raise ValueError("Student is already enrolled in this course")

    # Create enrollment
    new_enrollment = Enrollment(
        student_id=enrollment_data.student_id,
        course_id=enrollment_data.course_id
    )

    db.add(new_enrollment)

    try:
        db.commit()
        db.refresh(new_enrollment)
    except IntegrityError:
        db.rollback()
        raise ValueError("Enrollment database conflict")

    return new_enrollment


# GET ALL ENROLLMENTS
def get_enrollments(db: Session):
    enrollments = db.query(Enrollment).all()
    return enrollments


# GET ENROLLMENT BY ID
def get_enrollment_by_id(db: Session, enrollment_id: int):
    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id
    ).first()

    return enrollment