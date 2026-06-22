import asyncio
import os
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessageChunk
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from models.users import User
from utils.path_util import get_abs_path
from config.db_config import AsyncSessionLocal
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()


tavily = TavilySearch(
    max_results=2,
    topic="general",
    search_depth="basic",
    include_answer=True,
    tavily_api_key=os.getenv("TAVILY_API_KEY")
)

# deepseek模型初始化
model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    base_url=os.getenv("DASHSCOPE_BASE_URL"),
    api_key=os.getenv("DASHSCOPE_API_KEY"),
)

# 读取系统提示词
prompt_file_path = get_abs_path("prompts/agent_system.txt")
with open(prompt_file_path, "r", encoding="utf-8") as f:
    system_prompt = f.read()


# 头像修改工具
@tool
def modify_user_avatar(avatar_url: str) -> str:
    """
    修改用户头像工具
    # modify_user_avatar 工具调用强制规则
    1. 仅需入参 avatar_url（用户提供的头像图片链接）；
    2. 仅需引导用户上传图片url，拿到 avatar_url 后自动执行；
    3. 禁止向用户索要ID、token、账号信息；
    返回:
        修改成功返回"头像修改成功"，失败返回错误信息
    """
    from utils.context_store import get_uid
    from sqlalchemy import select

    user_id = get_uid()
    if not user_id:
        return "请重新登录后再操作头像修改。"

    # 同步工具内调用异步DB，推荐用 asyncio.run，替代手动新建loop
    async def _update():
        async with AsyncSessionLocal() as session:
            stmt = select(User).where(User.id == user_id)
            result = await session.execute(stmt)
            user = result.scalar_one_or_none()

            if not user:
                return "用户不存在"

            user.avatar = avatar_url
            await session.commit()
            return "头像修改成功！"

    try:
        return asyncio.run(_update())
    except Exception as e:
        return f"修改失败：{str(e)}"


# 网页搜索工具
@tool
def web_search(query: str) -> str:
    """
    网页搜索工具
    用于搜索网络上的信息
    
    参数:
        query: 搜索关键词
    
    返回:
        搜索结果摘要
    """
    try:
        # 调用 Tavily API 进行搜索
        response = tavily.invoke(query)
        
        # 整理搜索结果
        results = []
        for i, result in enumerate(response.get('results', []), 1):
            title = result.get('title', '')
            snippet = result.get('snippet', '')
            url = result.get('url', '')
            if title or snippet:
                results.append(f"{i}. {title}\n{snippet}\n链接: {url}")
        
        if results:
            return "\n\n".join(results)
        else:
            return "未找到相关信息"
    except Exception as e:
        return f"搜索失败：{str(e)}"


# 收集所有工具
tools = [modify_user_avatar, web_search]

# agent初始化
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=system_prompt,
    checkpointer=InMemorySaver()
)


async def chat(query: str, user_id: int = None):
    """
    流式对话agent接口
    :param query: 用户消息
    :param user_id: 用户ID
    :return:
    """
    message = HumanMessage(content=query)
    input_ctx = {
        "messages": [message],
    }
    config = {"configurable":{
        "thread_id": f"{user_id}",
        }
    }
    for chunk,metadata in agent.stream(
        input_ctx,
        config,
        stream_mode="messages"
    ):
        if isinstance(chunk, AIMessageChunk) and chunk.content:
            # 转义内容中的换行符，确保前端能正确接收
            content = chunk.content.replace("\n", "\\n").replace("\r", "\\r")
            yield f"data: {content}\n\n"
