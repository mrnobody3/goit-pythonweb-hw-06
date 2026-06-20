# goit-pythonweb-hw-06

Робота з базою даних PostgreSQL за допомогою SQLAlchemy, Alembic та Faker.

## Схема БД

- `groups` — групи
- `students` — студенти (належать до групи)
- `teachers` — викладачі
- `subjects` — предмети (із вказівкою викладача)
- `grades` — оцінки студентів з предметів із датою отримання

Моделі описані у [conf/models.py](conf/models.py).

## Встановлення

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## База даних (Docker)

```bash
docker run --name hw06-postgres -p 5432:5432 \
    -e POSTGRES_PASSWORD=mysecretpassword -d postgres
```

Рядок підключення задано у [conf/config.py](conf/config.py) і його можна
перевизначити змінною оточення `DATABASE_URL`, наприклад якщо порт 5432 зайнятий:

```bash
export DATABASE_URL="postgresql+psycopg2://postgres:mysecretpassword@localhost:5433/postgres"
```

## Міграції (Alembic)

```bash
alembic upgrade head        # застосувати міграції
# alembic revision --autogenerate -m "init tables"   # створити нову міграцію
```

## Наповнення даними

```bash
python seed.py
```

Створює 3 групи, 4 викладачі, 7 предметів, 40 студентів та до 20 оцінок у кожного
студента (використовується `Faker` та механізм сесій SQLAlchemy).

## Вибірки

```bash
python my_select.py
```

10 функцій у [my_select.py](my_select.py):

1. `select_1()` — 5 студентів із найбільшим середнім балом з усіх предметів.
2. `select_2(subject_id)` — студент із найвищим середнім балом з певного предмета.
3. `select_3(subject_id)` — середній бал у групах з певного предмета.
4. `select_4()` — середній бал на потоці (по всій таблиці оцінок).
5. `select_5(teacher_id)` — які курси читає певний викладач.
6. `select_6(group_id)` — список студентів у певній групі.
7. `select_7(group_id, subject_id)` — оцінки студентів у групі з певного предмета.
8. `select_8(teacher_id)` — середній бал, який ставить певний викладач.
9. `select_9(student_id)` — список курсів, які відвідує певний студент.
10. `select_10(student_id, teacher_id)` — курси, які певний викладач читає певному студенту.
