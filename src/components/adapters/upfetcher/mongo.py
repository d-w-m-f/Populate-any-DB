import os
from typing import Any, Dict
from motor.motor_asyncio import AsyncIOMotorClient
from components.ports.abc.upfetcher import UpfetcherPort

class MongoUpfetcher(UpfetcherPort):
    def __init__(self):
        self.uri = os.getenv("MONGO_UPFETCHER_URI", "mongodb://localhost:27017/")
        self.client = None

    async def connect(self) -> None:
        try:
            self.client = AsyncIOMotorClient(self.uri)
        except Exception as e:
            print(f"Failed to connect to MongoDB: {e}")

    async def disconnect(self) -> None:
        if self.client:
            self.client.close()

    async def insert_record(
        self, 
        target_namespace: str, 
        target_entity_name: str, 
        record: Dict[str, Any]
    ) -> Any:
        if not record or not self.client:
            return 0
            
        try:
            # Parse target_namespace for any sub-paths, default to "mock_db" if empty
            from shared.utils.path_parser import parse_target_path
            db_name = parse_target_path(target_namespace, separator=";", format_with=".") or "mock_db"
            
            # For Mongo, if there is a dot in db_name, we just use the first part as db
            # But usually it's just one name for Mongo.
            db = self.client[db_name]
            collection = db[target_entity_name]
            
            result = await collection.insert_one(record)
            return 1 if result.inserted_id else 0
        except Exception as e:
            print(f"Error inserting into MongoDB: {e}")
            return 0
