from datetime import datetime
from sqlalchemy import DateTime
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