from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, Text, Float, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class Node(Base):
    __tablename__ = "nodes"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[Optional[str]] = mapped_column(String(128), nullable=True)
    kind: Mapped[str] = mapped_column(String(32), default="sdr")
    endpoint: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(32), default="offline")
    last_seen: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    node_metadata: Mapped[Optional[dict]] = mapped_column("metadata", JSON, nullable=True)
