from app.modules.stocks.router import stocks_router
from fastapi import FastAPI

app = FastAPI()

app.include_router(router=stocks_router)