from sqlalchemy import text, insert, select, update
from database import asyncpg_engine, psycopg2_engine, psycopg_engine
from models import metadata_obj, workers_table

def create_metadata():
    metadata_obj.drop_all(psycopg_engine)
    metadata_obj.create_all(psycopg_engine)

def insert_data():
    with psycopg_engine.connect() as conn:
        # Выполнить через SQL запрос, с помощью text
        # staintment = """INSERT INTO workers (username) VALUES
        # ('Looty'),
        # ('Bon_Kai');"""
        # conn.execute(text(staintment))

        # Тоже самое, но через insert. Это немного медленнее, но выглядит лучше.
        staintment = insert(workers_table).values(
            [
                {"username": "Looty"},
                {"username": "Phonker"}
            ]
        )
        conn.execute(staintment)
        conn.commit()

def select_workers():
    with psycopg_engine.connect() as conn:
        query = select(workers_table)
        result = conn.execute(query)
        workers = result.all()
        # То же самое что и result = conn.execute(select(workers_table)).all()
        print(f"{workers=}")

def update_workers(worker_id: int = 1, new_username: str = "ФонкерПидорасЕбаный"):
    with psycopg_engine.connect() as conn:
        # statement = text("UPDATE workers SET username=:username WHERE id=:id")
        # statement = statement.bindparams(id = worker_id, username = new_username)
        statement = (
            update(workers_table)
            .values(username=new_username)
            .filter(workers_table.c.id == worker_id)
            # Или .filter_by(id=worker_id)
        )
        conn.execute(statement)
        conn.commit()
