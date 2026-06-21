from sqlalchemy import Index, Integer, String
# MySQL 专用 TINYINT
from sqlalchemy.dialects.mysql import TINYINT
from sqlalchemy.orm import mapped_column, Mapped

from models.base import Base


class User(Base):
    __tablename__ = "user"

    __table_args__ = (
        Index("idx_username", "username", unique=True),
    )

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="用户主键ID"
    )
    username: Mapped[str] = mapped_column(
        String(32), nullable=False, comment="登录用户名，唯一"
    )
    # 新增密码字段
    password: Mapped[str] = mapped_column(
        String(128), nullable=False, comment="加密后的用户密码"
    )
    nickname: Mapped[str] = mapped_column(
        String(32), nullable=False, default="", comment="用户昵称"
    )
    gender: Mapped[int] = mapped_column(
        TINYINT, nullable=False, default=0, comment="0未知 1男 2女"
    )
    bio: Mapped[str] = mapped_column(
        String(255), nullable=False, default="", comment="个人简介"
    )
    avatar: Mapped[str] = mapped_column(
        String(500), nullable=False, default="", comment="头像链接"
    )