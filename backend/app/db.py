import os
import sys

from dotenv import load_dotenv
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.exc import SQLAlchemyError

dotenv_path = "./.env"
load_dotenv(dotenv_path)

DATABASE_URL = f"postgresql+asyncpg://{os.getenv('DB_USER')}:{os.getenv('DB_PASS')}@localhost/ascend"

engine = create_async_engine(
    DATABASE_URL,
    pool_pre_ping = True,
    pool_size = 10,
    max_overflow = 20,
)

async_session = async_sessionmaker(engine, expire_on_commit=False)

async def check_db_conn():
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        print("Connected to DataBase")
    except SQLAlchemyError as e:
        print(f"Error connecting to DB: {e}")
        sys.exit(1)
