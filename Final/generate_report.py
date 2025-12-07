import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from smart_analyzer.db import get_session
from smart_analyzer.models import Student

# Получаем данные из базы
with get_session() as session:
    students = session.query(Student).all()
    data = pd.DataFrame([{
        "id": s.id,
        "name": s.name,
        "group": s.group,
        "score": s.score
    } for s in students])

if data.empty:
    print("Нет студентов в базе данных.")
else:
    print("=== Статистика по группам ===")
    grouped = data.groupby("group").agg(
        count=("id", "count"),
        avg_score=("score", "mean"),
        min_score=("score", "min"),
        max_score=("score", "max")
    ).reset_index()
    print(grouped)

    # Сохраняем статистику в CSV
    grouped.to_csv("student_statistics.csv", index=False)
    print("Статистика сохранена в student_statistics.csv")

    # Построим график среднего балла по группам
    plt.figure(figsize=(8, 5))
    plt.bar(grouped["group"], grouped["avg_score"], color="skyblue")
    plt.xlabel("Группа")
    plt.ylabel("Средний балл")
    plt.title("Средний балл студентов по группам")
    plt.ylim(0, 100)
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.savefig("avg_score_per_group.png")
    print("График среднего балла сохранен в avg_score_per_group.png")

    # Построим график распределения студентов по группам
    plt.figure(figsize=(8, 5))
    plt.bar(grouped["group"], grouped["count"], color="lightgreen")
    plt.xlabel("Группа")
    plt.ylabel("Количество студентов")
    plt.title("Количество студентов по группам")
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.savefig("student_count_per_group.png")
    print("График количества студентов сохранен в student_count_per_group.png")
