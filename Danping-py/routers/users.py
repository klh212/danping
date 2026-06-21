from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from common.deps import get_current_user
from common.response import success, fail
from crud.users import get_user_by_username, create_user, update_user, change_password
from models.users import User
from schemas.users import UserRequest, UserInfoRequest, ChangePasswordRequest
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
                "gender": user.gender
            }
        },
        msg="登录成功"
    )

# 修改用户信息
@router.put("/info")
async def update_user_info(user_data: UserInfoRequest, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    user = await update_user(user_data, user, db)
    return success(
        data={
            "userInfo": {
                "id": user.id,
                "username": user.username,
                "bio": user.bio,
                "avatar": user.avatar,
                "gender": user.gender
            }
        },
        msg="修改用户信息成功"
    )

# 修改密码
@router.put("/password")
async def change_user_password(password_data: ChangePasswordRequest, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await change_password(password_data, user, db)
    if not result:
        return fail(400, "当前密码错误")
    return success(data=None, msg="密码修改成功")