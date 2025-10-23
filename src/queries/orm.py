from database import Base, SyncSessionLocal, AsyncSessionLocal, psycopg_engine, asyncpg_engine
from models import WorkersOrm, ResumesOrm, Workload
from sqlalchemy import select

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

async def insert_description():
    desc_looty = ResumesOrm(
        title = "Looty, Sexy boy and very cute man",
        compensation = 2000000,
        workload = Workload.four_hours,
        worker_id = 1
    )

    desc_phonker = ResumesOrm(
        title = "Phonker, sin shluhi ebanoy i pidoras",
        compensation = 0,
        workload = Workload.twelfth_hours,
        worker_id = 2
    )

    async with AsyncSessionLocal() as session:
        session.add_all([desc_looty, desc_phonker])
        await session.commit()
        print()

async def select_workers(id: int = 1):
    async with AsyncSessionLocal() as session:
        find_worker = await session.get(WorkersOrm, id)
        query = select(WorkersOrm)
        temp = await session.execute(query)
        result = temp.scalars().all()
        print(f"{result=}\n{find_worker=}")

async def update_workers(id: int = 1, new_username: str = "SinSHluhiPhonkerAHAHAHHA"):
    async with AsyncSessionLocal() as session:
        find_worker = await session.get(WorkersOrm, id)
        find_worker.username = new_username
        await session.flush()
        await session.commit()



