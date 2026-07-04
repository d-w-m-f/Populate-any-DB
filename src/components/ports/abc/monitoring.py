from abc import ABC, abstractmethod
from typing import Optional, Any, Dict

class MonitoringPort(ABC):
    """
    Abstract Base Class for monitoring task execution events.
    """

    @abstractmethod
    async def connect(self) -> None:
        """
        Establishes a connection to the target monitoring technology.
        """
        pass

    @abstractmethod
    async def disconnect(self) -> None:
        """
        Gracefully closes the connection to the target monitoring technology.
        """
        pass

    @abstractmethod
    async def log_task_execution(
        self,
        task_name: str,
        args: Dict[str, Any],
        status: str,
        error: Optional[str] = None,
        traceback: Optional[str] = None
    ) -> None:
        """
        Logs a task execution event.
        
        Args:
            task_name (str): The name of the task being executed.
            args (dict): The arguments/payload passed to the task.
            status (str): The status of the execution (e.g., "SUCCESS", "FAILED").
            error (str, optional): A brief error message, if applicable. Defaults to None.
            traceback (str, optional): The full traceback string, if an exception occurred. Defaults to None.
        """
        pass
