from sqlalchemy import Table, String, Column, Integer, String, MetaData
from sqlalchemy.orm import Mapped, mapped_column
from typing import Optional, Annotated

from database import Base


# Создание таблицы в императивном стиле
metadata_obj = MetaData()

workers_table = Table(
    "workers",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("username", String)
)

# Создание таблиц в декларативном стиле
class WorkersOrm(Base):
    __tablename__ = "workers"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(nullable=None) # Или же можно написать Mapped[Optional[str]]
    