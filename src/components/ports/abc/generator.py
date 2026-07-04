from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from shared.dtos.task_dto import ModelToGenerate

class GeneratorPort(ABC):
    """
    Abstract Base Class for interacting with LLM models (e.g., local Ollama)
    to generate mock data based on a given schema.
    """

    @abstractmethod
    async def generate_model_mock(
        self,
        schema_definition: ModelToGenerate,
        instructions: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generates a single mock data entry that adheres to the provided schema.

        Args:
            schema_definition (ModelToGenerate): The schema definition derived from the task.
            instructions (Optional[str]): Any specific system prompts or context to guide the generation.

        Returns:
            Dict[str, Any]: A dictionary containing the generated data.
        """
        pass

    @abstractmethod
    async def check_health(self) -> bool:
        """
        Checks if the LLM service (like Ollama) is reachable and ready to generate.
        """
        pass
