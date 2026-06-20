from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.news import News


async def get_news_list(db:AsyncSession,category:str,offset:int,page_size:int):
    if category == "全部":
        stmt = select(News).offset(offset).limit(page_size)
    else:
        stmt = select(News).where(News.category == category).offset(offset).limit(page_size)
    result = await db.execute(stmt)
    return result.scalars().all()

async def get_news_count(db:AsyncSession,category:str):
    stmt = select(func.count(News.id)) if category == "全部" else select(func.count(News.id)).where(News.category == category)
    result = await db.execute(stmt)
    return result.scalar_one()