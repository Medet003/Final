import contextlib
import os
from typing import Iterator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from .models import Base, Student

DATABASE_URL = os.getenv("SDA_DATABASE_URL", "sqlite:///smart_data_analyzer.db")

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

def init_db() -> None:
    Base.metadata.create_all(bind=engine)

@contextlib.contextmanager
def get_session() -> Iterator[Session]:
    """Context manager that yields a SQLAlchemy session and handles commit/rollback."""
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

# Basic CRUD
def create_student(session: Session, name: str, group: str, score: float) -> Student:
    student = Student(name=name, group=group, score=score)
    session.add(student)
    session.flush()  # to get id
    return student
def update_student(session: Session, student_id: int, name: str, group: str, score: float):
    student = session.get(Student, student_id)
    if student:
        student.name = name
        student.group = group
        student.score = score
    return student


def get_all_students(session: Session):
    return session.query(Student).all()

def get_students_by_group(session: Session, group: str):
    return session.query(Student).filter(Student.group == group).all()

def update_student_score(session: Session, student_id: int, score: float):
    student = session.get(Student, student_id)
    if student:
        student.score = score
    return student

def delete_student(session: Session, student_id: int):
    student = session.get(Student, student_id)
    if student:
        session.delete(student)
    return student
