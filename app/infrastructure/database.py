import os
from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional


class Database:
    client: Optional[AsyncIOMotorClient] = None

    @classmethod
    async def connect_db(cls):
        # Get MongoDB URI from environment variable
        mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")

        cls.client = AsyncIOMotorClient(
            mongo_uri,
            tls=False,  # ✅ отключаем SSL/TLS
            ssl=False,
            serverSelectionTimeoutMS=5000
        )
        # Test connection
        await cls.client.admin.command('ping')
        print("✅ Connected to MongoDB successfully")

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