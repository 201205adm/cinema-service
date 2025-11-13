import os
from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional


class Database:
    client: Optional[AsyncIOMotorClient] = None

    @classmethod
    async def connect_db(cls):
        mongo_uri = os.getenv("MONGO_URI")
        if not mongo_uri:
            raise ValueError("MONGO_URI environment variable not set")

        cls.client = AsyncIOMotorClient(
            mongo_uri,
            serverSelectionTimeoutMS=60000,  # 60 seconds
            connectTimeoutMS=60000,
            socketTimeoutMS=60000,
        )

        # Test connection
        try:
            await cls.client.admin.command('ping')
            print("✅ Connected to MongoDB successfully")
        except Exception as e:
            print(f"❌ MongoDB connection failed: {e}")
            raise

    @classmethod
    async def close_db(cls):
        if cls.client:
            cls.client.close()
            print("❌ MongoDB connection closed")

    @classmethod
    def get_database(cls):
        db_name = os.getenv("DB_NAME", "cinema_db")
        return cls.client[db_name]

    @classmethod
    def get_collection(cls, name: str):
        db = cls.get_database()
        return db[name]