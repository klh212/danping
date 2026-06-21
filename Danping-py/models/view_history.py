from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Integer, UniqueConstraint
from models.Base import Base


class ViewHistory(Base):
    __tablename__ = "view_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="浏览记录主键")
    user_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="浏览用户ID，关联user表")
    news_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="浏览新闻ID，关联news表")

    __table_args__ = (
        UniqueConstraint("user_id", "news_id", name="uk_user_news"),
    )
