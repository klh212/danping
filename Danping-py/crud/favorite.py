from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from models.favorite import Favorite
from models.news import News


# 查询收藏状态
async def get_favorite_status(user_id: int, news_id: int, db: AsyncSession):
    stmt = select(Favorite).where(
        Favorite.user_id == user_id,
        Favorite.news_id == news_id
    )
    result = await db.execute(stmt)
    return result.scalar_one_or_none() is not None


# 添加收藏
async def add_favorite(user_id: int, news_id: int, db: AsyncSession):
    favorite = Favorite(user_id=user_id, news_id=news_id)
    db.add(favorite)
    await db.commit()
    await db.refresh(favorite)
    return favorite


# 删除收藏
async def remove_favorite(user_id: int, news_id: int, db: AsyncSession):
    stmt = select(Favorite).where(
        Favorite.user_id == user_id,
        Favorite.news_id == news_id
    )
    result = await db.execute(stmt)
    favorite = result.scalar_one_or_none()
    if favorite:
        await db.delete(favorite)
        await db.commit()
        return True
    return False


# 清空所有收藏
async def clear_all_favorites(user_id: int, db: AsyncSession):
    stmt = delete(Favorite).where(Favorite.user_id == user_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount


# 获取收藏列表
async def get_user_favorites(user_id: int, page: int = 1, page_size: int = 10, db: AsyncSession = None):
    skip = (page - 1) * page_size
    
    stmt = select(Favorite, News).join(News, Favorite.news_id == News.id)\
        .where(Favorite.user_id == user_id)\
        .order_by(Favorite.create_time.desc())\
        .offset(skip)\
        .limit(page_size)
    
    result = await db.execute(stmt)
    favorites = result.all()
    
    total_stmt = select(Favorite).where(Favorite.user_id == user_id)
    total_result = await db.execute(total_stmt)
    total = len(total_result.all())
    
    list_data = []
    for fav, news in favorites:
        list_data.append({
            "id": news.id,
            "title": news.title,
            "description": news.description or "",
            "image": news.image or "",
            "publisher": news.publisher,
            "publishTime": news.create_time.strftime("%Y-%m-%d %H:%M:%S"),
            "category": news.category,
            "readCount": news.readCount,
            "favoriteTime": fav.create_time.strftime("%Y-%m-%d %H:%M:%S")
        })
    
    return {
        "list": list_data,
        "total": total,
        "hasMore": total > page * page_size
    }
