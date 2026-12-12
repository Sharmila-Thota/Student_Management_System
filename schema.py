
from pydantic import BaseModel, ConfigDict


class Create_Student(BaseModel):
    name: str
    email: str
    age: int
    phone: int


class Update_Student(BaseModel):
    name: str
    email: str
    age: int
    phone: int


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    age: int
    phone: int


class Create_Course(BaseModel):
    course_name: str
    duration: int


class Update_Course(BaseModel):
    course_name: str
    duration: int


class CourseResponse(BaseModel):
    id: int
    course_name: str
    duration: int


class Create_Enrollment(BaseModel):
    student_id: int | None = None
    course_id: int | None = None


class StudentSummary(BaseModel):
    id: int
    name: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class CourseSummary(BaseModel):
    id: int
    course_name: str
    duration: int

    model_config = ConfigDict(from_attributes=True)


class EnrollmentUpdate(BaseModel):
    student_id: int | None = None
    course_id: int | None = None


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int

    model_config = ConfigDict(from_attributes=True)


class EnrollmentDetailResponse(BaseModel):
    id: int
    student: StudentSummary
    course: CourseSummary

    model_config = ConfigDict(from_attributes=True)

# from pydantic import BaseModel, ConfigDict
# class Create_Student(BaseModel):
#     name:str
#     email:str
#     age:int
#     phone:int


# class Update_Student(BaseModel):
#     name:str
#     email:str
#     age:int
#     phone:int

# class StudentResponse(BaseModel):
#     id:int
#     name:str
#     email:str
#     age:int
#     phone:int




# class Create_Course(BaseModel):
#      course_name:str
#      duration:int

# class Update_Course(BaseModel):
#      course_name:str
#      duration:int

# class CourseResponse(BaseModel):
#     id:int
#     course_name:str
#     duration:int


# class Create_Enrollment(BaseModel):
#     student_id:int|None=None
#     course_id:int|None=None

# class StudentSummary(BaseModel):
#     id: int
#     name: str
#     email: str
#     model_config = ConfigDict(from_attributes=True)
# class CourseSummary(BaseModel):
#     id: int
#     course_name: str
#     duration: int
#     model_config = ConfigDict(from_attributes=True)

# class EnrollmentUpdate(BaseModel):
#     student_id: int | None = None
#     course_id: int | None = None
# class EnrollmentResponse(BaseModel):
#     id: int
#     student_id: int
#     course_id: int
#     model_config = ConfigDict(from_attributes=True)

# class EnrollmentDetailResponse(BaseModel):
#     id: int
#     student: StudentSummary
#     course: CourseSummary
#     model_config = ConfigDict(from_attributes=True)

