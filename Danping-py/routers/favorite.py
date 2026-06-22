from fastapi import APIRouter
from fastapi.params import Query, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession

from common.deps import get_current_user
from common.response import success, fail
from config.db_config import get_db
from crud.favorite import get_favorite_status, add_favorite, remove_favorite, get_user_favorites, clear_all_favorites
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
    :param user:
    :param db:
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


@router.delete("/remove")
async def remove_user_favorite(
    newsId: int = Query(..., alias="newsId"),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    取消收藏
    :param newsId: 新闻ID
    :return: 是否取消成功
    """
    result = await remove_favorite(user.id, newsId, db)
    if not result:
        return fail(400, "未收藏该新闻")
    return success(data=None, msg="取消收藏成功")


@router.get("/list")
async def get_favorite_list(
    page: int = Query(1, ge=1),
    pageSize: int = Query(10, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    获取收藏列表
    :param page: 页码，默认为1
    :param pageSize: 每页条数，默认为10，最大值为100
    :return: 收藏列表
    """
    result = await get_user_favorites(user.id, page, pageSize, db)
    return success(data=result, msg="success")


@router.delete("/clear")
async def clear_all_user_favorites(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    清空所有收藏
    :return: 删除的记录数
    """
    count = await clear_all_favorites(user.id, db)
    return success(data=None, msg=f"成功删除{count}条收藏记录")
