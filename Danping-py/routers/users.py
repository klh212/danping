from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from common.response import success, fail
from crud.users import get_user_by_username, create_user
from schemas.users import UserRequest
from config.db_config import get_db


router = APIRouter(prefix='/user',tags=["users"])

#注册接口
@router.post("/register")
async def register(user_data: UserRequest, db: AsyncSession = Depends(get_db)):

    existing_user = await get_user_by_username(user_data.username, db)
    if existing_user:
        return fail(400, "用户已存在")
    user = await create_user(user_data.username, user_data.password, db)
    data_user = {
        "userInfo":{
            "id": user.id,
            "username": user.username,
            "bio": user.bio,
            "avatar": user.avatar,
        }
    }
    return success(data=data_user, msg="用户注册成功")