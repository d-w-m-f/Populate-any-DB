import os
import asyncpg
from typing import Any, Dict, List
from components.ports.abc.upfetcher import UpfetcherPort

class PostgresUpfetcher(UpfetcherPort):
    def __init__(self):
        self.dsn = os.getenv("POSTGRES_UPFETCHER_DSN", "postgresql://postgres:postgres@localhost:5432/postgres")
        self.pool = None

    async def connect(self) -> None:
        try:
            self.pool = await asyncpg.create_pool(self.dsn)
        except Exception as e:
            print(f"Failed to connect to Postgres: {e}")

    async def disconnect(self) -> None:
        if self.pool:
            await self.pool.close()

    async def insert_record(
        self, 
        target_namespace: str, 
        target_entity_name: str, 
        record: Dict[str, Any]
    ) -> Any:
        if not record or not self.pool:
            return 0

        from shared.utils.path_parser import parse_target_path
        
        # Format "schema;table" -> "schema.table". If no target_namespace, just "table"
        parsed_path = parse_target_path(target_namespace, separator=";", format_with=".")
        full_target = f"{parsed_path}.{target_entity_name}" if parsed_path else target_entity_name

        keys = list(record.keys())
        columns = ", ".join(keys)
        
        row_placeholders = []
        flat_values = []
        
        param_idx = 1
        for key in keys:
            row_placeholders.append(f"${param_idx}")
            flat_values.append(record.get(key))
            param_idx += 1
        values_list = f"({', '.join(row_placeholders)})"

        query = f"INSERT INTO {full_target} ({columns}) VALUES {values_list}"
        
        try:
            async with self.pool.acquire() as conn:
                result = await conn.execute(query, *flat_values)
                # Parse result e.g., 'INSERT 0 1'
                try:
                    inserted = int(result.split(" ")[2])
                    return inserted
                except:
                    return 1
        except Exception as e:
            print(f"Error inserting into Postgres: {e}")
            return 0
