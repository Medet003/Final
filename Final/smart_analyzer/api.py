from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from sqlalchemy import func
from .db import get_session, create_student, delete_student
from .models import Student
from .handlers import HandlerRegistry

app = FastAPI(title="Smart Data Analyzer API")

# ---------------------------
# CREATE
# ---------------------------
@app.post("/students")
def create_student_api(student: dict):
    name = student.get("name")
    group = student.get("group")
    score = student.get("score")
    if name is None or score is None:
        raise HTTPException(status_code=400, detail="Name and score are required")
    with get_session() as session:
        new_student = create_student(session, name=name, group=group, score=score)
        return {"id": new_student.id, "name": new_student.name, "group": new_student.group, "score": new_student.score}

# ---------------------------
# READ ALL
# ---------------------------
@app.get("/students", response_model=List[dict])
def read_students():
    with get_session() as session:
        students = session.query(Student).all()
        return [{"id": s.id, "name": s.name, "group": s.group, "score": s.score} for s in students]

# ---------------------------
# READ ONE
# ---------------------------
@app.get("/students/{student_id}")
def read_single(student_id: int):
    with get_session() as session:
        student = session.get(Student, student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return {"id": student.id, "name": student.name, "group": student.group, "score": student.score}

# ---------------------------
# UPDATE
# ---------------------------
@app.put("/students/{student_id}")
def update_student_api(student_id: int, data: dict):
    with get_session() as session:
        updated = session.get(Student, student_id)
        if not updated:
            raise HTTPException(status_code=404, detail="Student not found")
        # обновляем поля, если переданы
        updated.name = data.get("name", updated.name)
        updated.group = data.get("group", updated.group)
        updated.score = data.get("score", updated.score)
        return {"id": updated.id, "name": updated.name, "group": updated.group, "score": updated.score}

# ---------------------------
# DELETE
# ---------------------------
@app.delete("/students/{student_id}")
def delete_student_api(student_id: int):
    with get_session() as session:
        deleted = delete_student(session, student_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Student not found")
        return {"message": "Student deleted successfully"}

# ---------------------------
# FILTER
# ---------------------------
@app.get("/students/filter", response_model=List[dict])
def filter_students(
    group: Optional[str] = Query(None),
    min_score: Optional[float] = Query(None),
    max_score: Optional[float] = Query(None)
):
    with get_session() as session:
        query = session.query(Student)
        if group:
            query = query.filter(Student.group == group)
        if min_score is not None:
            query = query.filter(Student.score >= min_score)
        if max_score is not None:
            query = query.filter(Student.score <= max_score)
        students = query.all()
        return [{"id": s.id, "name": s.name, "group": s.group, "score": s.score} for s in students]

# ---------------------------
# GROUPING + AGGREGATION
# ---------------------------
@app.get("/students/grouped")
def grouped_students():
    with get_session() as session:
        results = session.query(
            Student.group,
            func.count(Student.id).label("count"),
            func.avg(Student.score).label("avg_score"),
            func.min(Student.score).label("min_score"),
            func.max(Student.score).label("max_score")
        ).group_by(Student.group).all()
        return [
            {
                "group": g,
                "count": c,
                "avg_score": float(a) if a else None,
                "min_score": float(mi) if mi else None,
                "max_score": float(ma) if ma else None
            }
            for g, c, a, mi, ma in results
        ]

# ---------------------------
# STATS: Handler Registry
# ---------------------------
@app.get("/stats/{handler_name}")
def stats(handler_name: str):
    handler_cls = HandlerRegistry.get(handler_name)
    if not handler_cls:
        raise HTTPException(status_code=404, detail="Handler not found")
    handler = handler_cls()
    with get_session() as session:
        rows = [{"id": s.id, "name": s.name, "group": s.group, "score": s.score} for s in session.query(Student).all()]
    return {"handler": handler_name, "result": handler.handle(rows)}
