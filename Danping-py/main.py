from fastapi import FastAPI
from routers import news, users, favorite, view_history, ai_chat
from utils.register_exception import register_exception_handlers
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()



register_exception_handlers(app)

app.include_router(news.router)
app.include_router(users.router)
app.include_router(favorite.router)
app.include_router(view_history.router)
app.include_router(ai_chat.router)
