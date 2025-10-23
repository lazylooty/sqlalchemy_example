from sqlalchemy import create_engine, String
from sqlalchemy.orm import Session, sessionmaker, DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from typing import Annotated, Generator

from time import sleep
from config import settings

psycopg_engine = create_engine(
    settings.DB_URL_psycopg,
    echo = True,
    # pool_size = 5,
    # max_overflow = 10
)

psycopg2_engine = create_engine(
    settings.DB_URL_psycopg2,
    echo = True,
    # pool_size = 5,
    # max_overflow = 10
)

asyncpg_engine = create_async_engine(
    settings.DB_URL_asyncpg,
    echo = True,
    # pool_size = 0, # Без ограничения на подключения
    # max_overflow = 0
)

# Для подключения к базе данных можно использовать:
# 1
# with engine.connect() as conn:
#     pass
# 2
# async def async_engine():
#     async with asyncpg_engine.connect() as conn:
#         await sleep(1)
# Для запуска асинхронных функций необходимо импортировать asyncio 
# и вызвать функцию через asyncio.run(ваша_прекрасная_функция())

# Для создания сессии, сначало нужно создать генератор сессий
# импортировав из sqlalchemy.orm sessionmaker
SyncSessionLocal = sessionmaker(
    bind=psycopg_engine,
    autoflush=False,
    expire_on_commit=False,
    # class_=Session # Явно указать, что это синхронная сессия.
    # Необязательно.
)

AsyncSessionLocal = async_sessionmaker(
    bind=asyncpg_engine,
    autoflush=False,
    expire_on_commit=False,
    # class_=AsyncSession # Явно указать, что это aсинхронная сессия.
    # Необязательно.
)

# Так же можно использовать sessionmaker вместо async_sessionmaker
# для создания асинхронной сессии

# AsyncSessionLocal = sessionmaker(
#     bind=asyncpg_engine,
#     autoflush=False,
#     expire_on_commit=False,
#     class_=AsyncSession # -----Обязательно!------ 
#     # Иначе создастся синхронная фабрика сессий
#     # и при попытке выполнения любых операций, которые используют движок, 
#     # будут выдаваться ошибки и ничего не будет работать.
# )

#  Создание type alias для создания псевдонима типа c дополнительными метаданными
str_256 = Annotated[str, 256]

class Base(DeclarativeBase):
    type_annotation_map = {
        str_256: String(256)
    }