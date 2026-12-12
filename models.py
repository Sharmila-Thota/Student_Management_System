from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class Student(Base):
    __tablename__= "students"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(20))
    email=Column(String(20))
    age=Column(Integer)
    phone=Column(Integer)
    enrollments=relationship("Enrollment",back_populates="student")

class Course(Base):
    __tablename__="courses"

    id=Column(Integer,primary_key=True,index=True)
    course_name=Column(String(20))
    duration=Column(Integer)
    enrollments=relationship("Enrollment",back_populates="course")


# class Enrollment(Base):
#     __tablename__="enrollments"
#     id=Column(Integer,primary_key=True,index=True)
#     student_id=Column(Integer,ForeignKey("students.id"), nullable=False)
#     course_id=Column(Integer,ForeignKey("courses.id"), nullable=False)
#     student=relationship("Student",back_populates="enrollments")
class Enrollment(Base):
    __tablename__="enrollments"

    id=Column(Integer,primary_key=True,index=True)
    student_id=Column(Integer,ForeignKey("students.id"), nullable=False)
    course_id=Column(Integer,ForeignKey("courses.id"), nullable=False)

    student=relationship("Student",back_populates="enrollments")
    course=relationship("Course",back_populates="enrollments")