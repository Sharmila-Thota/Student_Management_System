
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schema import Create_Enrollment, EnrollmentUpdate, EnrollmentResponse
from services import enrollment_services

router = APIRouter()


@router.post("/", response_model=EnrollmentResponse)
def create_enrollment(
    enrollment: Create_Enrollment,
    db: Session = Depends(get_db)
):
    try:
        return enrollment_services.create_enrollment(db, enrollment)

    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=list[EnrollmentResponse])
def get_enrollments(db: Session = Depends(get_db)):
    return enrollment_services.get_enrollments(db)


@router.get("/{enrollment_id}", response_model=EnrollmentResponse)
def get_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db)
):
    enrollment = enrollment_services.get_enrollment_by_id(db, enrollment_id)

    if enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")

    return enrollment


@router.patch("/{enrollment_id}", response_model=EnrollmentResponse)
def update_enrollment(
    enrollment_id: int,
    enrollment: EnrollmentUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated_enrollment = enrollment_services.update_enrollment(
            db, enrollment_id, enrollment
        )

        if updated_enrollment is None:
            raise HTTPException(status_code=404, detail="Enrollment not found")

        return updated_enrollment

    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{enrollment_id}")
def delete_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db)
):
    deleted_enrollment = enrollment_services.delete_enrollment(
        db, enrollment_id
    )

    if deleted_enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")

    return deleted_enrollment



# # from fastapi import APIRouter,Depends,HTTPException,status
# # from sqlalchemy.orm import Session
# # from sqlalchemy.exc import IntegrityError
# # from database import get_db
# # from models import Student,Course,Enrollment
# # from schema import (
# #     Create_Enrollment,
# #     EnrollmentDetailResponse,
# #     EnrollmentResponse,
# #     EnrollmentUpdate
# # )
# # router = APIRouter()

# # # @router.get("/")
# # # def get_enrollments():
# # #     return {
# # #         "message": "All enrollments"
# # #     }

# # # @router.post("/")
# # # def create_enrollment():
# # #     return {
# # #         "message": "Enrollment created successfully"
# # #     }


# # @router.post("/",response_model=EnrollmentResponse)
# # def create_enrollmet(enrollment_data:Create_Enrollment,db:Session=Depends(get_db)):
# #     student=db.query(Student).filter(Student.id==enrollment_data.student_id).first()
# #     if not student:
# #         raise HTTPException(status_code=404,detail= "student not found")
# #     course=db.query(Course).filter(Course.id==enrollment_data.course_id).first()
# #     if not course:
# #         raise HTTPException(status_code=404,detail= "course not found")
# #     existing_enrollment = db.query(Enrollment).filter(Enrollment.student_id == enrollment_data.student_id,Enrollment.course_id == enrollment_data.course_id).first()
# #     if existing_enrollment:
# #          raise HTTPException(status_code=404,detail= "student already enrolled")
# #     new_enrollment = Enrollment(student_id=enrollment_data.student_id,course_id=enrollment_data.course_id)

# #     db.add(new_enrollment)

# #     try:
# #         db.commit()
# #         db.refresh(new_enrollment)
# #     except IntegrityError:
# #         db.rollback()
# #         raise HTTPException(
# #             status_code=409,
# #             detail="Enrollment could not be created because of a database conflict"
# #         )
# #     return new_enrollment


# # @router.get("/",response_model=list[EnrollmentDetailResponse])
# # def get_all_enrollments(db: Session = Depends(get_db)):
# #     enrollments = db.query(Enrollment).all()
# #     return enrollments




# # @router.get(
# #     "/{enrollment_id}",
# #     response_model=EnrollmentDetailResponse
# # )
# # def get_enrollment(enrollment_id: int,db: Session = Depends(get_db)):
# #     enrollment = db.query(Enrollment).filter( Enrollment.id == enrollment_id).first()
# #     if not enrollment:
# #         raise HTTPException(status_code=404,detail="Enrollment not found")
# #     return enrollment


# # # @router.delete("/{enrollment_id}")
# # # def delete_enrollment(enrollment_id: int,db: Session = Depends(get_db)):
# # #     enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()
# # #     if not enrollment:
# # #         raise HTTPException(status_code=404, detail="Enrollment not found")
# # #     db.delete(enrollment)
# # #     db.commit()
# # #     return {
# # #         "message": "Enrollment deleted successfully"
# # #     }


# # @router.patch("/{enrollment_id}", response_model=EnrollmentResponse)
# # def update_enrollment(
# #     enrollment_id: int,
# #     enrollment_data: EnrollmentUpdate,
# #     db: Session = Depends(get_db)
# # ):
# #     enrollment = db.query(Enrollment).filter(
# #         Enrollment.id == enrollment_id
# #     ).first()

# #     if not enrollment:
# #         raise HTTPException(
# #             status_code=404,
# #             detail="Enrollment not found"
# #         )

# #     update_data = enrollment_data.model_dump(exclude_unset=True)

# #     if not update_data:
# #         raise HTTPException(
# #             status_code=400,
# #             detail="Provide at least one field to update"
# #         )

# #     if any(value is None for value in update_data.values()):
# #         raise HTTPException(
# #             status_code=400,
# #             detail="Student ID and Course ID cannot be null"
# #         )

# #     new_student_id = update_data.get("student_id", enrollment.student_id)
# #     new_course_id = update_data.get("course_id", enrollment.course_id)

# #     student = db.query(Student).filter(
# #         Student.id == new_student_id
# #     ).first()

# #     if not student:
# #         raise HTTPException(
# #             status_code=404,
# #             detail="Student not found"
# #         )

# #     course = db.query(Course).filter(
# #         Course.id == new_course_id
# #     ).first()

# #     if not course:
# #         raise HTTPException(
# #             status_code=404,
# #             detail="Course not found"
# #         )

# #     existing_enrollment = db.query(Enrollment).filter(
# #         Enrollment.student_id == new_student_id,
# #         Enrollment.course_id == new_course_id,
# #         Enrollment.id != enrollment_id
# #     ).first()

# #     if existing_enrollment:
# #         raise HTTPException(
# #             status_code=409,
# #             detail="Student already enrolled in this course"
# #         )

# #     enrollment.student_id = new_student_id
# #     enrollment.course_id = new_course_id

# #     db.commit()
# #     db.refresh(enrollment)

# #     return enrollment

# # @router.delete("/{enrollment_id}")
# # def delete_enrollment(enrollment_id: int,db: Session = Depends(get_db)):
# #     enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()
# #     if not enrollment:
# #         raise HTTPException(status_code=404, detail="Enrollment not found")
# #     db.delete(enrollment)
# #     db.commit()
# #     return {
# #         "message": "Enrollment deleted successfully"
# #     }
# #     cxv



# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from database import get_db
# from schema import EnrollmentCreate, EnrollmentUpdate, EnrollmentResponse
# from services import enroll_services

# router = APIRouter()


# @router.post("/", response_model=EnrollmentResponse)
# def create_enrollment(
#     enrollment: EnrollmentCreate,
#     db: Session = Depends(get_db)
# ):
#     try:
#         return enroll_services.create_enrollment(db, enrollment)
#     except LookupError as e:
#         raise HTTPException(status_code=404, detail=str(e))
#     except ValueError as e:
#         raise HTTPException(status_code=400, detail=str(e))


# @router.get("/", response_model=list[EnrollmentResponse])
# def get_enrollments(db: Session = Depends(get_db)):
#     return enroll_services.get_enrollments(db)


# @router.get("/{enrollment_id}", response_model=EnrollmentResponse)
# def get_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
#     enrollment = enroll_services.get_enrollment_by_id(db, enrollment_id)

#     if enrollment is None:
#         raise HTTPException(status_code=404, detail="Enrollment not found")

#     return enrollment


# @router.patch("/{enrollment_id}", response_model=EnrollmentResponse)
# def update_enrollment(
#     enrollment_id: int,
#     enrollment: EnrollmentUpdate,
#     db: Session = Depends(get_db)
# ):
#     try:
#         updated_enrollment = enroll_services.update_enrollment(
#             db, enrollment_id, enrollment
#         )

#         if updated_enrollment is None:
#             raise HTTPException(status_code=404, detail="Enrollment not found")

#         return updated_enrollment

#     except LookupError as e:
#         raise HTTPException(status_code=404, detail=str(e))


# @router.delete("/{enrollment_id}")
# def delete_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
#     deleted_enrollment = enroll_services.delete_enrollment(db, enrollment_id)

#     if deleted_enrollment is None:
#         raise HTTPException(status_code=404, detail="Enrollment not found")

#     return deleted_enrollment
