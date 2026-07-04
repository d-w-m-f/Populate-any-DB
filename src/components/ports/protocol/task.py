from typing import Protocol
from pydantic import validate_call

class TaskProtocol(Protocol):
    @validate_call
    async def run(self):
        ...