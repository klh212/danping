from datetime import datetime

from sqlalchemy import select, func, update
from sqlalchemy.ext.asyncio import AsyncSession

from models.news import News



# 获取资讯分页列表
async def get_news_list(db: AsyncSession, category: str, offset: int, page_size: int):
    if category == "全部":
        stmt = select(News).offset(offset).limit(page_size)
    else:
        stmt = select(News).where(News.category == category).offset(offset).limit(page_size)
    result = await db.execute(stmt)
    return result.scalars().all()

# 统计总条数
async def get_news_count(db: AsyncSession, category: str):
    stmt = select(func.count(News.id)) if category == "全部" else select(func.count(News.id)).where(News.category == category)
    result = await db.execute(stmt)
    return result.scalar_one()

# 根据id获取影视资讯详情
async def get_news_detail(db: AsyncSession, news_id: int):
    stmt = select(News).where(News.id == news_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

#更新资讯浏览量
async def update_news_read_count(db: AsyncSession, news_id: int):
    stmt = update(News).where(News.id == news_id).values(readCount=News.readCount + 1)
    result = await db.execute(stmt)
    await db.commit()

    return result.rowcount > 0

# 获取相关影视资讯
async def get_related_news(db: AsyncSession, category: str, news_id: int):
    stmt = select(News.id, News.title, News.image).where(
        category == News.category,
        news_id != News.id
    ).order_by(
        News.readCount.desc(),
        News.create_time.desc()
    ).limit(4)
    result = await db.execute(stmt)
    return result.all()
