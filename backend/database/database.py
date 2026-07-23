from sqlalchemy.ext.asyncio import (
    create_async_engine,
    AsyncSession,
)

from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite+aiosqlite:///void.db"

engine = create_async_engine(
    DATABASE_URL,
    echo=True,
)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

from database.models import Base


async def init_database():
    """
    Creates all database tables.
    """

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)