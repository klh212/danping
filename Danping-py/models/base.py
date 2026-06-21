
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import DateTime, alias
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column


class Base(DeclarativeBase):
    create_time: Mapped[datetime] = mapped_column(
        DateTime,
        name="createTime",
        default=lambda: datetime.now(),
        comment="创建时间"

    )
    update_time: Mapped[datetime] = mapped_column(
        DateTime,
        name="updateTime",
        default=lambda: datetime.now(),
        onupdate=lambda: datetime.now(),
        comment="更新时间"
    )

class NewsItemBase(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    image: Optional[str] = None
    publisher: Optional[str] = None
    category: str
    readCount: int
    create_time: Optional[datetime] = Field(None, alias="createTime")

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

