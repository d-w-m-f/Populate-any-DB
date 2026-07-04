import os
from datetime import datetime, timezone
from typing import Optional, Any, Dict
from motor.motor_asyncio import AsyncIOMotorClient
from components.ports.abc.monitoring import MonitoringPort

class MongoMonitoring(MonitoringPort):
    def __init__(self):
        self.uri = os.getenv("MONGO_MONITORING_URI", "mongodb://localhost:27017/")
        self.client = None

    async def connect(self) -> None:
        try:
            self.client = AsyncIOMotorClient(self.uri)
        except Exception as e:
            print(f"Failed to connect to MongoDB Monitoring: {e}")

    async def disconnect(self) -> None:
        if self.client:
            self.client.close()

    async def log_task_execution(
        self,
        task_name: str,
        args: Dict[str, Any],
        status: str,
        error: Optional[str] = None,
        traceback: Optional[str] = None
    ) -> None:
        if not self.client:
            return

        try:
            db = self.client["monitoring_db"]
            collection = db["task_logs"]

            document = {
                "task_name": task_name,
                "args": args,
                "status": status,
                "error": error,
                "traceback": traceback,
                "created_at": datetime.now(timezone.utc)
            }

            await collection.insert_one(document)
        except Exception as e:
            print(f"Error logging task execution to MongoDB: {e}")
