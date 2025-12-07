from fastapi.testclient import TestClient
from smart_analyzer.api import app
from smart_analyzer.db import get_session, create_student

client = TestClient(app)

def setup_test_student(name="Test Student", group="A", score=85):
    with get_session() as session:
        student = create_student(session, name=name, group=group, score=score)
        return student.id

def test_read_students():
    student_id = setup_test_student()
    r = client.get("/students")
    assert r.status_code == 200
    assert any(s["id"] == student_id for s in r.json())

def test_create_student():
    payload = {"name": "New Student", "group": "B", "score": 90}
    r = client.post("/students", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == payload["name"]
    assert data["group"] == payload["group"]
    assert data["score"] == payload["score"]

def test_update_student():
    student_id = setup_test_student()
    payload = {"name": "Updated Student", "group": "C", "score": 95}
    r = client.put(f"/students/{student_id}", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == payload["name"]
    assert data["group"] == payload["group"]
    assert data["score"] == payload["score"]

def test_delete_student():
    student_id = setup_test_student()
    r = client.delete(f"/students/{student_id}")
    assert r.status_code == 200
    assert r.json()["message"] == "Student deleted successfully"

def test_filter_students():
    student_id = setup_test_student(group="X", score=88)
    # Передаём параметры как числа
    r = client.get("/students/filter", params={"group": "X", "min_score": 80, "max_score": 90})
    assert r.status_code == 200
    results = r.json()
    assert any(s["id"] == student_id for s in results)

def test_grouped_students():
    setup_test_student(group="G1", score=70)
    setup_test_student(group="G1", score=90)
    r = client.get("/students/grouped")
    assert r.status_code == 200
    groups = [g["group"] for g in r.json()]
    assert "G1" in groups
