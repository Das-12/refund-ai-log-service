from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class LogEntry(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    method: str
    url: str
    user_agent: Optional[str]
    ip_address: Optional[str]
    token: Optional[str]
    user_id: Optional[str]
    request_body: Optional[dict]
    response_body: Optional[dict]
    status_code: int


class CountLogEntry(BaseModel):
    created_on: datetime = Field(default_factory=datetime.utcnow)
    company: int
    api_key: str
    user: int