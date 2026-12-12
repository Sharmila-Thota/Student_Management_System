
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import Course


def create_course(db: Session, course_data):
    new_course = Course(
        course_name=course_data.course_name,
        duration=course_data.duration
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course


def get_courses(db: Session):
    courses = db.query(Course).all()
    return courses


def get_course_by_id(db: Session, course_id: int):
    course = db.query(Course).filter(Course.id == course_id).first()

    return course


def update_course(db: Session, course_id: int, course_data):
    course = db.query(Course).filter(Course.id == course_id).first()

    if course is None:
        return None

    if course_data.course_name is not None:
        course.course_name = course_data.course_name

    if course_data.duration is not None:
        course.duration = course_data.duration

    db.commit()
    db.refresh(course)

    return course


def delete_course(db: Session, course_id: int):
    course = db.query(Course).filter(Course.id == course_id).first()

    if course is None:
        return None

    db.delete(course)
    db.commit()

    return {
        "message": "Course deleted successfully"
    }



# from sqlalchemy.orm import Session
# from sqlalchemy.exc import IntegrityError
# from models import Course
# from schema import Create_Course, Update_Course
# def create_course(db: Session, course_data:Create_Course ):
#     new_course = Course(course_name=course_data.course_name,duration=course_data.duration)
#     db.add(new_course)
#     db.commit()
#     db.refresh(new_course)
#     return new_course

# def get_course_by_id(db: Session, course_id: int):
#     course = db.query(Course).filter( Course.id == course_id).first()
#     return course


# def update_course(db: Session,course_id: int,course_data: CourseUpdate):
#     # Find the course
#     course = db.query(Course).filter(Course.id == course_id).first()
#     if not course:
#         return None

#     # Get only the fields provided by the user
#     update_data = course_data.model_dump(exclude_unset=True)

#     if not update_data:
#         raise ValueError("Provide at least one field to update")

#     if any(value is None for value in update_data.values()):
#         raise ValueError("Course fields cannot be null")

#     # Update course fields
#     for key, value in update_data.items():
#         setattr(course, key, value)

#     # Save changes
#     try:
#         db.commit()
#         db.refresh(course)
#     except IntegrityError:
#         db.rollback()
#         raise ValueError("Course update caused a database conflict")
#     return course


# def delete_course(db: Session, course_id: int):
#     course = db.query(Course).filter(
#         Course.id == course_id
#     ).first()

#     if not course:
#         return None

#     try:
#         db.delete(course)
#         db.commit()
#     except IntegrityError:
#         db.rollback()
#         raise ValueError(
#             "Cannot delete course because enrollment records exist"
#         )

#     return True



