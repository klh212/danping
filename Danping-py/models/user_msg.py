from pydantic import BaseModel, Field


class UserMessage(BaseModel):
    """用户发送的消息模型"""
    user_id: int = Field(..., description="用户ID", gt=0)
    message: str = Field(..., description="用户消息内容", min_length=1, max_length=2000)
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "user_id": 1,
                "message": "你好，请介绍一下FastAPI"
            }
        }
    }



