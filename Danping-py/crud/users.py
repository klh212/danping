from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models.users import User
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
