from fastapi import APIRouter
from fastapi.params import Query, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession

from common.deps import get_current_user
from common.response import success, fail
from config.db_config import get_db
from crud.favorite import get_favorite_status, add_favorite
from models.users import User

router = APIRouter(prefix='/favorite',tags=["favorite"])

@router.get("/check")
async def check_favorite(
    news_id: int = Query(..., alias="id"),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    检查用户是否收藏了该新闻
    :param news_id: 资讯id
    :return: 收藏状态
    """
    status = await get_favorite_status(user.id, news_id, db)
    return success(data=status, msg="查询收藏状态成功")


@router.post("/add")
async def add_user_favorite(
    newsId: int = Body(..., embed=True),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    添加收藏
    :param newsId: 新闻ID
    :return: 是否收藏成功
    """
    result = await add_favorite(user.id, newsId, db)
    return success(data=result, msg="收藏成功")
