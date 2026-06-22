from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from models.user_msg import UserMessage
from crud.ai_chat import chat as ai_chat

router = APIRouter(prefix='/chat', tags=["chat"])


@router.post("")
async def chat(user_message: UserMessage):
    """
    流式对话接口
    :param user_message: 用户消息（包含user_id和message）
    :return: 流式响应
    """
    # 将 user_id 传递给 chat 函数
    return StreamingResponse(
        ai_chat(user_message.message, user_message.user_id),
        media_type="text/event-stream",
    )
