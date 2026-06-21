
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from cache.news_cache import get_cache_new_list, set_cache_news_list
from models.base import NewsItemBase
from models.news import News
import logging

log = logging.getLogger(__name__)

# 获取资讯分页列表
async def get_news_list(db: AsyncSession, category: str, offset: int, page_size: int):
    cache_new_list =  await get_cache_new_list(category,offset,page_size)
    if cache_new_list:
        log.info("命中缓存")
        return [News(**item) for item in cache_new_list]

    if category == "全部":
        stmt = select(News).offset(offset).limit(page_size)
    else:
        stmt = select(News).where(News.category == category).offset(offset).limit(page_size)
    result = await db.execute(stmt)
    new_list = result.scalars().all()

    if new_list:
        new_data = [NewsItemBase.model_validate(item).model_dump(mode="json",by_alias=False) for item in new_list]
        await set_cache_news_list(category,offset,page_size,new_data)
    return new_list