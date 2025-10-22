from database import Base, SyncSessionLocal, AsyncSessionLocal, psycopg_engine, asyncpg_engine
from models import WorkersOrm
from sqlalchemy.orm import NO_KEY


def create_tables():
    Base.metadata.drop_all(psycopg_engine)
    Base.metadata.create_all(psycopg_engine)

"""
Вставка данных в таблицы
"""

# def insert_workers():
#     worker_sasha = WorkersOrm(username = "Sasha")
#     worker_tema = WorkersOrm(username = "Tema")
#     with SyncSessionLocal() as session:
#         session.add_all([worker_sasha, worker_tema])
#         session.commit()
#         print(worker_sasha)

async def insert_workers():
    worker_sasha = WorkersOrm(username = "Sasha")
    worker_tema = WorkersOrm(username = "Tema")
    async with AsyncSessionLocal() as session:
        session.add_all([worker_sasha, worker_tema])
        await session.commit()
        print(worker_sasha)