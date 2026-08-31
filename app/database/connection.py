"""MongoDB connection manager using Motor async client."""
import logging
from typing import Any
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from pymongo.errors import PyMongoError
from app.core.settings import settings
from app.database.collections import Collections

logger: logging.Logger = logging.getLogger(__name__)
REQUIRED_COLLECTIONS=[Collections.USERS.value]  # Add other required collections here as needed

class MongoManager:
    """This class responsible for handling mongo db connection."""
    client: AsyncIOMotorClient[Any] | None = None
    db: AsyncIOMotorDatabase[Any] | None = None

    @classmethod
    async def connect(cls) -> None:
        """ Create the Motor client, verify connectivity, ensure DB, collections, and indexes."""
        cls.client= AsyncIOMotorClient(
            settings.mongo_uri,
            serverSelectionTimeoutMS=5000
        )
        # Step 1: check that the Mongodb is reachable or not
        try:
            await cls.client.admin.command("ping")
            logger.info("MongoDB connected  successfully.")
        except Exception as error:
            cls.client.close()
            cls.client= None
            error_msg = (
                f"Could not connect MongoDB at URI: {settings.mongo_uri}. "
                f"Make sure MongoDB is running. Error: {error}"
            )
            logger.error(error_msg)
            raise ConnectionError(error_msg) from error

        # Step 2: Added Database name
        client = cls.client
        assert client is not None
        cls.db = client.get_database(settings.db_name)
        logger.info("Using database: %s", settings.db_name)

        # ── Step 3: Ensure collections exist ──
        await cls._ensure_collections()

    @classmethod
    async def _ensure_collections(cls):
        """This service if collection doesn't exists then create one."""
        if cls.client is None:
            raise RuntimeError("MongoDB is not initialized.")

        if cls.db is None:
            raise RuntimeError("Database is not initialized.")

        existing_collection = await cls.db.list_collection_names()
        for collection_name in REQUIRED_COLLECTIONS:
            if collection_name in existing_collection:
                logger.info("Collection %s exists db.", collection_name)
            else:
                await cls.db.create_collection(collection_name)
                logger.info("Collection %s created in db.", collection_name)

        await cls.db[Collections.USERS.value].create_index("email", unique=True)
        logger.info("Unique index ensured on users.email.")

    @classmethod
    def get_database(cls) -> AsyncIOMotorDatabase[Any]:
        """FastAPI dependency that returns the database."""
        if cls.db is None:
            raise RuntimeError("Database not initialized. Call MongoManager.connect() first.")
        return cls.db

    @classmethod
    def on_close(cls)->None:
        """Gracefully close the Motor client."""
        if cls.client:
            cls.client.close()
            logger.info("MongoDb connection closed.")

    @classmethod
    async def is_mongodb_connected(cls) -> bool:
        """This method checks MongoDB connection and give boolean response."""
        try:
            if cls.client is None:
                return False
            await cls.client.admin.command("ping")
            return True
        except PyMongoError:
            return False
