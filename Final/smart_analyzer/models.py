from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    group = Column(String, nullable=True)
    score = Column(Float, nullable=False)

    def __repr__(self) -> str:
        return f"<Student(id={self.id}, name={self.name}, score={self.score})>"
