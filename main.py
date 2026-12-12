from fastapi import FastAPI
from routers import students,courses,enrolls
from database import Base,engine
import models

app=FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(students.router,prefix="/students",tags=['Students'])
app.include_router(courses.router,prefix="/courses",tags=['Courses'])
app.include_router(enrolls.router,prefix="/enrolls",tags=['Enrolls'])


@app.get('/')
def Home():
    return "I'm Belongs to Main Application......"
