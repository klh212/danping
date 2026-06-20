from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from config.db_config import get_db
from crud.users import get_user_by_id
from utils.jwtUtil import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/user/login")

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
):
    user_id = decode_token(token)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token无效或已过期",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = await get_user_by_id(user_id, db)
    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")
    return user