from abc import ABC, abstractmethod
from typing import Any, Dict, List

class UpfetcherPort(ABC):
    """
    Abstract Base Class for integrating with output databases.
    Responsible for managing connections and persisting the generated mock data.
    """

    @abstractmethod
    async def connect(self) -> None:
        """
        Establishes a connection to the target technology.
        """
        pass

    @abstractmethod
    async def disconnect(self) -> None:
        """
        Gracefully closes the connection to the target technology.
        """
        pass

    @abstractmethod
    async def insert_record(
        self, 
        target_namespace: str, 
        target_entity_name: str, 
        record: Dict[str, Any]
    ) -> Any:
        """
        Persists a single record into a target entity.

        Args:
            target_namespace (str): The path to the entity (e.g. database, schema). Separated by ';' originally.
            target_entity_name (str): The final destination name (e.g. table, collection).
            record (Dict[str, Any]): The generated record to insert.
            
        Returns:
            Any: Could return an insert result object or the number of rows inserted.
        """
        pass
