from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Integer, DateTime, UniqueConstraint
from models.Base import Base

class Favorite(Base):
    __tablename__ = "favorite"
    # 主键
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="收藏自增主键")

    user_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="收藏用户ID，关联user表")
    news_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="收藏影评/内容ID，关联content表")
    # 联合唯一索引
    __table_args__ = (
        UniqueConstraint("user_id", "news_id", name="uk_user_content"),
    )