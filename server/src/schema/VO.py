from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional


from pydantic import BaseModel, Field
from uuid import UUID, uuid4

class messageVO(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    msg: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class chatVO(BaseModel):
    token: str
    messages: List[messageVO]
    name: str
    session_start: str = Field(default_factory=lambda: datetime.now().isoformat())