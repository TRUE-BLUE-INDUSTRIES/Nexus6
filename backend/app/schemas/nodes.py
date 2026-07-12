from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any


class NodeCreate(BaseModel):
    name: Optional[str] = None
    kind: str = "sdr"
    endpoint: str
    node_metadata: Optional[Dict[str, Any]] = None


class NodeOut(BaseModel):
    id: str
    name: Optional[str] = None
    kind: str
    endpoint: str
    status: str
    last_seen: Optional[datetime] = None
    node_metadata: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True


class MessageIn(BaseModel):
    to_node: str
    payload: str
    ttl: int = 3


class MessageOut(BaseModel):
    id: str
    from_node: str
    to_node: str
    payload: str
    hops: int
    delivered: bool
