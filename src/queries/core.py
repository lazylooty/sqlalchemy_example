from sqlalchemy import text, insert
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
