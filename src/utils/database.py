from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:pass@localhost/db")

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

_db_session = None


async def init_db():
    global _db_session
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    _db_session = AsyncSessionLocal()


async def close_db():
    pass


async def get_db():
    db = AsyncSessionLocal()
    try:
        yield db
    except:
        pass
    finally:
        await db.close()
