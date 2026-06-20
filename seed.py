"""Fill the database with random data using Faker.

Run after applying migrations:
    python seed.py
"""

import random
from datetime import date, timedelta

from faker import Faker

from conf.db import DBSession
from conf.models import Grade, Group, Student, Subject, Teacher

fake = Faker("uk_UA")

NUMBER_GROUPS = 3
NUMBER_TEACHERS = 4
NUMBER_SUBJECTS = 7
NUMBER_STUDENTS = 40
MAX_GRADES_PER_STUDENT = 20

# Range of dates over which grades could have been received.
DATE_START = date(2024, 9, 1)
DATE_END = date(2025, 6, 1)


def random_date() -> date:
    span = (DATE_END - DATE_START).days
    return DATE_START + timedelta(days=random.randint(0, span))


def seed() -> None:
    session = DBSession()
    try:
        groups = [Group(name=f"Група-{i + 1}") for i in range(NUMBER_GROUPS)]
        session.add_all(groups)

        teachers = [Teacher(fullname=fake.name()) for _ in range(NUMBER_TEACHERS)]
        session.add_all(teachers)
        session.flush()  # assign ids so we can reference them below

        subjects = [
            Subject(name=name, teacher=random.choice(teachers))
            for name in random.sample(
                [
                    "Математика",
                    "Фізика",
                    "Хімія",
                    "Біологія",
                    "Історія",
                    "Інформатика",
                    "Філософія",
                    "Економіка",
                    "Англійська мова",
                    "Географія",
                ],
                NUMBER_SUBJECTS,
            )
        ]
        session.add_all(subjects)

        students = [
            Student(fullname=fake.name(), group=random.choice(groups))
            for _ in range(NUMBER_STUDENTS)
        ]
        session.add_all(students)
        session.flush()

        grades = []
        for student in students:
            for _ in range(random.randint(1, MAX_GRADES_PER_STUDENT)):
                grades.append(
                    Grade(
                        student=student,
                        subject=random.choice(subjects),
                        grade=random.randint(1, 12),
                        date_received=random_date(),
                    )
                )
        session.add_all(grades)

        session.commit()
        print(
            f"Seeded: {len(groups)} groups, {len(teachers)} teachers, "
            f"{len(subjects)} subjects, {len(students)} students, "
            f"{len(grades)} grades."
        )
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    seed()
