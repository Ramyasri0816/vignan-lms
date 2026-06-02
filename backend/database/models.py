from sqlalchemy import Column, Integer, String, Date
from database.connection import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100))

    email = Column(String(100), unique=True)

    password = Column(String(255))

    role = Column(String(50))

    department = Column(String(100))


class Course(Base):

    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)

    course_name = Column(String(100))

    faculty_name = Column(String(100))


class Attendance(Base):

    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(Integer)

    subject = Column(String(100))

    date = Column(Date)

    status = Column(String(20))