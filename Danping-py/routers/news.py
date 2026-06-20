from fastapi import APIRouter, Query
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession


from config.db_config import get_db
from crud import news

router = APIRouter(prefix='/news',tags=["news"])

@router.get("/list")
async  def get_news(
        category: str,
        page: int =1,
        page_size: int = Query(1, alias="pageSize",le=100),
        db: AsyncSession = Depends(get_db)
):
    offset = (page -1 ) * page_size
    new_list = await news.get_news_list(db,category,offset,page_size)
    total = await news.get_news_count(db,category)
    has_more = (offset + len(new_list)) < total
    return {
        "code":200,
        "message":"Hello",
        "data":{
            "list":new_list,
            "total":total,
            "hasMore":has_more
        }
    }