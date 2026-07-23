from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.routes import router

from database.database import init_database


@asynccontextmanager
async def lifespan(app: FastAPI):

    await init_database()

    print("=" * 60)
    print("Database Initialized")
    print("=" * 60)

    yield


app = FastAPI(
    lifespan=lifespan,
)

app.include_router(router)