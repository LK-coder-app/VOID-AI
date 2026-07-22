from fastapi import FastAPI

from api.routes import router
from config.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
)

app.include_router(router)