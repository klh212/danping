from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from models.users import User
from schemas.users import UserRequest, UserInfoRequest, ChangePasswordRequest
from utils.security import verify_password
from utils.security import get_hash_password


#根据用户名查询用户是否存在
async def get_user_by_username(username: str, db: AsyncSession):
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

#创建用户
async def create_user(username: str, password: str, db: AsyncSession):
    print(password)
    hash_password = get_hash_password(password)
    user = User(username=username, password=hash_password)
    db.add(user)
    await db.flush()
    await db.refresh(user)
    await db.commit()
    return user

#根据用户id查用户数据
async def get_user_by_id(user_id: int, db: AsyncSession):
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

#修改用户信息
async def update_user(user_data: UserInfoRequest, user: User, db: AsyncSession):
    if user_data.bio is not None:
        user.bio = user_data.bio
    if user_data.avatar is not None:
        user.avatar = user_data.avatar
    await db.commit()
    await db.refresh(user)
    return user

#修改密码
async def change_password(user_data: ChangePasswordRequest, user: User, db: AsyncSession):
    if not verify_password(user_data.oldPassword, user.password):
        return None
    user.password = get_hash_password(user_data.newPassword)
    await db.commit()
    await db.refresh(user)
    return user
