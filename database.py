from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

url="mysql+pymysql://root:Sharmila%403@localhost:3306/student_management"
engine=create_engine(url)


SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

Base=declarative_base()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        