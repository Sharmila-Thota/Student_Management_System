

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schema import Create_Course, Update_Course, CourseResponse
from services import course_services

router = APIRouter()


@router.post("/", response_model=CourseResponse)
def create_course(course: Create_Course, db: Session = Depends(get_db)):
    return course_services.create_course(db, course)


@router.get("/", response_model=list[CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return course_services.get_courses(db)


@router.get("/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = course_services.get_course_by_id(db, course_id)

    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    return course


@router.patch("/{course_id}", response_model=CourseResponse)
def update_course(
    course_id: int,
    course: Update_Course,
    db: Session = Depends(get_db)
):
    updated_course = course_services.update_course(db, course_id, course)

    if updated_course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    return updated_course


@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    deleted_course = course_services.delete_course(db, course_id)

    if deleted_course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    return deleted_course

# from fastapi import APIRouter,Depends,HTTPException,status
# from models import Course
# from database import get_db
# from sqlalchemy.orm import Session
# from schema import Create_Course,Update_Course,CourseResponse
# router=APIRouter()
# # @router.get("/")
# # def get_courses():
# #     return{
# #         "message":"All courses"
# #     }
# # @router.get("/{course_id}")
# # def get_course(course_id:int):
# #     return{
# #         "course_id:couse_id"
# #         "message":"Course details"
# #     }

# # @router.post("/")
# # def create_course():
# #     return {
# #         "message":"course created successfully"
# #     }


# @router.post("/",response_model=CourseResponse)
# # def CreateCourse(course:Create_Course,db:Session=Depends(get_db)):
# #     new_course=Course(course_name=course.course_name,duration=course.duration)
# #     db.add(new_course)
# #     db.commit()
# #     db.refresh(new_course)
# #     return new_course


# @router.get("/",response_model=list[CourseResponse])
# # def get_Courses(db:Session=Depends(get_db)):
# #     course=db.query(Course).all()
# #     return course


# @router.get("/{course_id}",response_model=list[CourseResponse])
# # def get_CoursesbyId(course_id:int,db:Session=Depends(get_db)):
# #     course=db.query(Course).filter(Course.id==course_id).all()
# #     if course is None:
# #         raise HTTPException(status_code=404,detail="Course Id not Found")
# #     return course








# @router.patch("/",response_model=CourseResponse)
# # def update_course(course_id:int,course_update:Update_Course,db:Session=Depends(get_db)):
# #     course=db.query(Course).filter(Course.id==course_id).first()
# #     if course is None:
# #         raise HTTPException(status_code=404,detail="Course not found")
# #     course.course_name=course_update.course_name
# #     course.duration=course_update.duration
# #     db.commit()
# #     db.refresh(course)
# #     return course



# @router.delete("/{course_id}")
# # def delete_course(course_id:int,db:Session=Depends(get_db)):
# #     course=db.query(Course).filter(Course.id==course_id).first()
# #     if course is None:
# #         raise HTTPException(status_code=404,detail="Course is not found")
# #     db.delete(course)
# #     db.commit()
# #     db.refresh(course)
# #     return {
# #         "message":"Course deleted successfully"
# #     }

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

























