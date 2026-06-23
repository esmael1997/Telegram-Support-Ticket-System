from sqlalchemy import text
from app.db.session import AsyncSessionLocal


async def test_database_connection():
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT version();"))
        version = result.scalar_one()

        print("\n Database Connected Successfully!")
        print("PostgreSQL Version:", version)
        