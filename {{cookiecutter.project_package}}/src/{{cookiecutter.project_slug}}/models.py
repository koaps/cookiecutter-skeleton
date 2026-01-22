from dataclasses import dataclass

from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


metadata = SQLModel.metadata


@dataclass
class Config(SQLModel, table=True):
    """Configuration model class."""

    __table_args__ = (UniqueConstraint("name"),)
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    value: str
