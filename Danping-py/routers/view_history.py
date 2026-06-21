from fastapi import APIRouter
from fastapi.params import Query, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession

from common.deps import get_current_user
from common.response import success, fail
from config.db_config import get_db
from crud.view_history import add_view_history, get_view_history_list, delete_view_history, clear_all_view_history
from models.users import User

router = APIRouter(prefix="/view_history", tags=["view_history"])


@router.post("/add")
async def add_user_view_history(
    newsId: int = Body(..., embed=True),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    添加浏览记录
    :param newsId: 新闻ID
    :return: 是否添加成功
    """
    result = await add_view_history(user.id, newsId, db)
    return success(data=result, msg="添加浏览记录成功")


@router.get("/list")
async def get_view_history_list_api(
    page: int = Query(1, ge=1),
    pageSize: int = Query(10, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    获取浏览历史列表
    :param page: 页码，默认为1
    :param pageSize: 每页条数，默认为10，最大值为100
    :return: 浏览历史列表
    """
    result = await get_view_history_list(user.id, page, pageSize, db)
    return success(data=result, msg="success")


@router.delete("/remove")
async def remove_user_view_history(
    newsId: int = Query(..., alias="newsId"),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    删除单条浏览记录
    :param newsId: 新闻ID
    :return: 是否删除成功
    """
    result = await delete_view_history(user.id, newsId, db)
    if not result:
        return fail(400, "浏览记录不存在")
    return success(data=None, msg="删除浏览记录成功")


@router.delete("/clear")
async def clear_all_user_view_history(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    清空所有浏览记录
    :return: 删除的记录数
    """
    count = await clear_all_view_history(user.id, db)
    return success(data=None, msg=f"成功删除{count}条浏览记录")
