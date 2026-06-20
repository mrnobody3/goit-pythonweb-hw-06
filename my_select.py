"""Ten data selections from the university database.

Each function opens its own SQLAlchemy session, runs a query and returns
the result. Run this module directly to print every selection:
    python my_select.py
"""

from sqlalchemy import desc, func

from conf.db import DBSession
from conf.models import Grade, Group, Student, Subject, Teacher


def select_1():
    """Find the 5 students with the highest average grade across all subjects."""
    with DBSession() as session:
        return (
            session.query(
                Student.id,
                Student.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade"),
            )
            .join(Grade, Grade.student_id == Student.id)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .limit(5)
            .all()
        )


def select_2(subject_id: int):
    """Find the student with the highest average grade in a given subject."""
    with DBSession() as session:
        return (
            session.query(
                Student.id,
                Student.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade"),
            )
            .join(Grade, Grade.student_id == Student.id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .limit(1)
            .first()
        )


def select_3(subject_id: int):
    """Find the average grade per group for a given subject."""
    with DBSession() as session:
        return (
            session.query(
                Group.id,
                Group.name,
                func.round(func.avg(Grade.grade), 2).label("avg_grade"),
            )
            .select_from(Grade)
            .join(Student, Student.id == Grade.student_id)
            .join(Group, Group.id == Student.group_id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Group.id, Group.name)
            .order_by(Group.name)
            .all()
        )


def select_4():
    """Find the average grade across the whole stream (all grades)."""
    with DBSession() as session:
        return (
            session.query(func.round(func.avg(Grade.grade), 2).label("avg_grade"))
            .scalar()
        )


def select_5(teacher_id: int):
    """Find which courses a given teacher reads."""
    with DBSession() as session:
        return (
            session.query(Subject.id, Subject.name)
            .filter(Subject.teacher_id == teacher_id)
            .order_by(Subject.name)
            .all()
        )


def select_6(group_id: int):
    """Find the list of students in a given group."""
    with DBSession() as session:
        return (
            session.query(Student.id, Student.fullname)
            .filter(Student.group_id == group_id)
            .order_by(Student.fullname)
            .all()
        )


def select_7(group_id: int, subject_id: int):
    """Find the grades of students in a given group for a given subject."""
    with DBSession() as session:
        return (
            session.query(
                Student.fullname,
                Grade.grade,
                Grade.date_received,
            )
            .select_from(Grade)
            .join(Student, Student.id == Grade.student_id)
            .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
            .order_by(Student.fullname, Grade.date_received)
            .all()
        )


def select_8(teacher_id: int):
    """Find the average grade a given teacher gives across their subjects."""
    with DBSession() as session:
        return (
            session.query(
                func.round(func.avg(Grade.grade), 2).label("avg_grade")
            )
            .select_from(Grade)
            .join(Subject, Subject.id == Grade.subject_id)
            .filter(Subject.teacher_id == teacher_id)
            .scalar()
        )


def select_9(student_id: int):
    """Find the list of courses a given student attends."""
    with DBSession() as session:
        return (
            session.query(Subject.id, Subject.name)
            .select_from(Grade)
            .join(Subject, Subject.id == Grade.subject_id)
            .filter(Grade.student_id == student_id)
            .distinct()
            .order_by(Subject.name)
            .all()
        )


def select_10(student_id: int, teacher_id: int):
    """Find the courses a given teacher reads to a given student."""
    with DBSession() as session:
        return (
            session.query(Subject.id, Subject.name)
            .select_from(Grade)
            .join(Subject, Subject.id == Grade.subject_id)
            .filter(
                Grade.student_id == student_id,
                Subject.teacher_id == teacher_id,
            )
            .distinct()
            .order_by(Subject.name)
            .all()
        )


if __name__ == "__main__":
    print("select_1 — Top 5 students by average grade:")
    for row in select_1():
        print("  ", row)

    print("\nselect_2 — Best student in subject 1:")
    print("  ", select_2(1))

    print("\nselect_3 — Average grade per group in subject 1:")
    for row in select_3(1):
        print("  ", row)

    print("\nselect_4 — Average grade across the stream:")
    print("  ", select_4())

    print("\nselect_5 — Courses read by teacher 1:")
    for row in select_5(1):
        print("  ", row)

    print("\nselect_6 — Students in group 1:")
    for row in select_6(1):
        print("  ", row)

    print("\nselect_7 — Grades in group 1 for subject 1:")
    for row in select_7(1, 1):
        print("  ", row)

    print("\nselect_8 — Average grade given by teacher 1:")
    print("  ", select_8(1))

    print("\nselect_9 — Courses attended by student 1:")
    for row in select_9(1):
        print("  ", row)

    print("\nselect_10 — Courses teacher 1 reads to student 1:")
    for row in select_10(1, 1):
        print("  ", row)
