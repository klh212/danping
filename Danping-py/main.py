from fastapi import FastAPI
from routers import news, users

app = FastAPI()

app.include_router(news.router)
app.include_router(users.router)