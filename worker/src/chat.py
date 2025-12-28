from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

class Message(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    msg: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
