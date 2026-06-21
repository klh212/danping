from fastapi import FastAPI
from routers import news, users
from utils.register_exception import register_exception_handlers

app = FastAPI()

register_exception_handlers(app)

app.include_router(news.router)
app.include_router(users.router)