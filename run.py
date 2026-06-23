import asyncio
from app.db.test_connection import test_database_connection

if __name__ == "__main__":
    asyncio.run(test_database_connection())
