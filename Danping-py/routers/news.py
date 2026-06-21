from fastapi import APIRouter, Query, HTTPException
from fastapi.params import Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession
from common.response import success, fail
from config.db_config import get_db
from crud import news, news_cache

"""
    影视资讯模块接口
"""
router = APIRouter(prefix='/news',tags=["news"])

# 影视资讯分页列表接口
@router.get("/list")
async  def get_news(
        category: str,
        pageNum: int =1,
        page_size: int = Query(1, alias="pageSize",le=100),
        db: AsyncSession = Depends(get_db)
):
    offset = (pageNum -1 ) * page_size
    new_list = await news_cache.get_news_list(db,category,offset,page_size)
    total = await news.get_news_count(db,category)
    has_more = (offset + len(new_list)) < total
    page_data = {
        "list": new_list,
        "total": total,
        "hasMore": has_more
    }
    return success(data=page_data, msg="新闻列表查询成功")

#影视资讯详情接口
@router.get("/detail/{id}")
async def get_news_detail(news_id: int = Path(...,alias="id"),db: AsyncSession = Depends(get_db)):
    news_detail = await news.get_news_detail(db,news_id)
    if not news_detail:
        return fail(400,"资讯详情不存在")
    read_res = await news.update_news_read_count(db,news_detail.id)
    if not read_res:
        raise HTTPException(status_code=500,detail="更新浏览量失败")
    # 推荐资讯
    related_list = await news.get_related_news(db, news_detail.category, news_detail.id)
    related_news = [
        {
            "id": item.id,
            "title": item.title,
            "image": item.image,
        }
        for item in related_list
    ]
    data_detail = {
        "id": news_detail.id,
        "title": news_detail.title,
        "publisher": news_detail.publisher,
        "category": news_detail.category,
        "readCount": news_detail.readCount,
        "image": news_detail.image,
        "content": news_detail.content,
        "createTime": news_detail.create_time,
        "relatedNews":related_news
    }
    return success(data=data_detail, msg="新闻详情查询成功")