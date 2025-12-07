from smart_analyzer.db import init_db, get_session, create_student, delete_student

def test_db_crud(tmp_path):
    import os
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from smart_analyzer import models

    db_file = tmp_path / "test.db"
    engine = create_engine(f"sqlite:///{db_file}")
    models.Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    s = create_student(session, "Test", "A", 90)
    assert s.id is not None
    assert session.query(models.Student).count() == 1
    delete_student(session, s.id)
    assert session.query(models.Student).count() == 0
