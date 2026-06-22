from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from common.deps import get_current_user
from models.user_msg import UserMessage
from crud.ai_chat import chat as ai_chat
from models.users import User
from utils.context_store import set_uid, clear_uid

router = APIRouter(prefix='/chat', tags=["chat"])


@router.post("")
async def chat(user_message: UserMessage, user: User = Depends(get_current_user)):
    """
    流式对话接口
    :param user:
    :param user_message: 用户消息（包含user_id和message）
    :return: 流式响应
    """
    async def safe_stream():
        # 进入流生成器再设置上下文
        token_ctx = set_uid(user.id)
        try:
            # 流式迭代所有输出
            async for chunk in ai_chat(user_message.message, user_message.user_id):
                yield chunk
        finally:
            # 流结束/异常中断都会执行清理，彻底释放上下文
            clear_uid()
    return StreamingResponse(
        safe_stream(),
        media_type="text/event-stream",
    )
