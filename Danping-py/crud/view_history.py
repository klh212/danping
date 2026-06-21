from datetime import datetime

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from models.view_history import ViewHistory
from models.news import News


# 添加浏览记录（若已存在则更新时间）
async def add_view_history(user_id: int, news_id: int, db: AsyncSession):
    stmt = select(ViewHistory).where(
        ViewHistory.user_id == user_id,
        ViewHistory.news_id == news_id
    )
    result = await db.execute(stmt)
    history = result.scalar_one_or_none()

    if history:
        # 已存在则更新浏览时间
        history.update_time = datetime.now()
        await db.commit()
        await db.refresh(history)
        return history
    else:
        # 不存在则新建
        history = ViewHistory(user_id=user_id, news_id=news_id)
        db.add(history)
        await db.commit()
        await db.refresh(history)
        return history


# 获取浏览历史列表（分页）
async def get_view_history_list(user_id: int, page: int = 1, page_size: int = 10, db: AsyncSession = None):
    skip = (page - 1) * page_size

    stmt = select(ViewHistory, News).join(News, ViewHistory.news_id == News.id) \
        .where(ViewHistory.user_id == user_id) \
        .order_by(ViewHistory.create_time.desc()) \
        .offset(skip) \
        .limit(page_size)

    result = await db.execute(stmt)
    histories = result.all()

    total_stmt = select(ViewHistory).where(ViewHistory.user_id == user_id)
    total_result = await db.execute(total_stmt)
    total = len(total_result.all())

    list_data = []
    for history, news in histories:
        list_data.append({
            "id": news.id,
            "title": news.title,
            "description": news.description or "",
            "image": news.image or "",
            "publisher": news.publisher,
            "category": news.category,
            "readCount": news.readCount,
            "viewTime": history.create_time.strftime("%Y-%m-%d %H:%M:%S")
        })

    return {
        "list": list_data,
        "total": total,
        "hasMore": total > page * page_size
    }


# 删除单条浏览记录
async def delete_view_history(user_id: int, news_id: int, db: AsyncSession):
    stmt = select(ViewHistory).where(
        ViewHistory.user_id == user_id,
        ViewHistory.news_id == news_id
    )
    result = await db.execute(stmt)
    history = result.scalar_one_or_none()
    if history:
        await db.delete(history)
        await db.commit()
        return True
    return False


# 清空所有浏览记录
async def clear_all_view_history(user_id: int, db: AsyncSession):
    stmt = delete(ViewHistory).where(ViewHistory.user_id == user_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount
