import os
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

USER = os.getenv("POSTGRES_USER", "mdm_user")
PASSWORD = os.getenv("POSTGRES_PASSWORD", "mdm_secret_password")
DB_NAME = os.getenv("POSTGRES_DB", "mdm_database")
DATABASE_URL = f"postgresql+asyncpg://{USER}:{PASSWORD}@localhost:5432/{DB_NAME}"

engine = create_async_engine(
    DATABASE_URL,
    echo=True,          
    pool_size=5,        
    max_overflow=10,    
)

async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False, 
)

class Base(DeclarativeBase):
    pass

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()