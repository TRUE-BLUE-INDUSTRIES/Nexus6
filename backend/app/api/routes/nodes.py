from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid

from app.core.database import get_db
from app.models.node import Node
from app.schemas.nodes import NodeCreate, NodeOut

router = APIRouter()


@router.post("/nodes", response_model=NodeOut)
def register_node(payload: NodeCreate, db: Session = Depends(get_db)):
    node = Node(
        id=uuid.uuid4().hex,
        name=payload.name,
        kind=payload.kind,
        endpoint=payload.endpoint,
        status="online",
        metadata=payload.node_metadata,
    )
    db.add(node)
    db.commit()
    db.refresh(node)
    return node

@router.get("/nodes", response_model=list[NodeOut])
def list_nodes(db: Session = Depends(get_db)):
    return db.query(Node).order_by(Node.last_seen.desc()).all()

@router.get("/nodes/{node_id}", response_model=NodeOut)
def get_node(node_id: str, db: Session = Depends(get_db)):
    node = db.get(Node, node_id)
    if not node:
        raise HTTPException(status_code=404, detail="node not found")
    return node
