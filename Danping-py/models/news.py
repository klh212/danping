from datetime import datetime
from sqlalchemy import DateTime, Index
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import Integer, String, Text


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

class News(Base):
    __tablename__ = "news"

    # 对应上面两条索引
    __table_args__ = (
        Index("idx_news_category", "category"),
        Index("idx_news_createtime", "createTime"),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment="新闻主键ID"
    )
    title: Mapped[str] = mapped_column(
        String(13),
        nullable=False,
        comment="新闻标题"
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        comment="新闻简介"
    )
    publisher: Mapped[str] = mapped_column(
        String(7),
        nullable=False,
        comment="发布者"
    )
    category: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        comment="影视资讯分类"
    )
    readCount: Mapped[int] = mapped_column(
        Integer,
        default=0,
        comment="阅读量"
    )
    image: Mapped[str | None] = mapped_column(
        String(500),
        comment="封面图片链接"
    )
    content: Mapped[str | None] = mapped_column(
        Text,
        comment="新闻详情内容"
    )
    def __repr__(self):
        return f"<News(id={self.id}, title='{self.title}', category='{self.category}', publisher='{self.publisher}')>"