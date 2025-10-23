from sqlalchemy import Table, String, Column, Integer, String, MetaData, ForeignKey, func, text
from sqlalchemy.orm import Mapped, mapped_column, foreign
from datetime import datetime
from typing import Optional, Annotated
from enum import Enum

from database import Base, str_256


# Создание таблицы в императивном стиле
metadata_obj = MetaData()

workers_table = Table(
    "workers",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("username", String)
)

# Создание таблиц в декларативном стиле

## Зависимости для таблиц

# Создание алиаса типа (type alias) для сокращения кода
intpk = Annotated[int, mapped_column(primary_key=True)]
created_at = mapped_column(server_default=text("TIMEZONE('utc', now())"))
updated_at = mapped_column(
        server_default=text("TIMEZONE('utc', now())"),
        onupdate=datetime.utcnow
    )

# Создание Enum
class Workload(Enum):
    twelfth_hours = "12 hours"
    eight_hours = "8 hours"
    four_hours = "4 hours"


## Таблицы
class WorkersOrm(Base):
    __tablename__ = "workers"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[Optional[str]] # Или же можно написать = mapped_column()


class ResumesOrm(Base):
    __tablename__ = "resumes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str_256]
    compensation: Mapped[Optional[int]]
    workload: Mapped[Workload]
    worker_id: Mapped[int] = mapped_column(ForeignKey("workers.id", ondelete="CASCADE")) # Или же ForeginKey(WorkersOrm.id)
    created_at: Mapped[datetime] = mapped_column(server_default=text("TIMEZONE('utc', now())")) # Для того что бы сервер
    # устанавливал дефолтное значение нужно использовать server_default=__Дефолтное_значение__, 
    # а для того чтобы приложение устанавливало дефолтное значение нужно использовать default=__Дефолтное_значение__
    updated_at: Mapped[datetime] = mapped_column(
        server_default=text("TIMEZONE('utc', now())"),
        onupdate=datetime.utcnow
    )
