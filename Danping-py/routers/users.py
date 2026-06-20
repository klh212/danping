from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from common.response import success, fail
from crud.users import get_user_by_username, create_user
from schemas.users import UserRequest
from config.db_config import get_db
from utils.jwtUtil import create_access_token
from utils.security import verify_password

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

# 登录接口
@router.post("/login")
async def login(login_data: UserRequest, db: AsyncSession = Depends(get_db)):
    user = await get_user_by_username(login_data.username, db)
    # 校验账号、密码
    if not user or not verify_password(login_data.password, user.password):
        return fail(401, "用户名或密码错误")

    # 仅登录时生成token
    access_token = create_access_token(user.id)
    return success(
        data={
            "token": access_token,
            "userInfo": {
                "id": user.id,
                "username": user.username,
                "bio": user.bio,
                "avatar": user.avatar,
            }
        },
        msg="登录成功"
    )