from fastapi import APIRouter
from app.schemas.nodes import MessageIn, MessageOut
from app.mesh.protocol.engine import ProtocolEngine, MeshMessage, NodeAddr

router = APIRouter()
engine = ProtocolEngine()

@router.get("/health")
def health():
    return {"status": "ok", "service": "nexus6", "peers": len(engine.neighbors())}

@router.post("/mesh/send", response_model=MessageOut)
def send(msg: MessageIn):
    peers = [NodeAddr(node_id=n.node_id, endpoint="") for n in engine.neighbors()]
    message = MeshMessage(from_node="local", to_node=msg.to_node, payload=msg.payload.encode(), ttl=msg.ttl)
    out = engine.forward(message, peers)
    delivered = len(out) > 0
    return MessageOut(id=message.id, from_node=message.from_node, to_node=msg.to_node, payload=msg.payload, hops=message.hops + len(out), delivered=delivered)

@router.get("/mesh/neighbors")
def neighbors():
    return {"count": len(engine.neighbors()), "nodes": [{"node_id": n.node_id, "last_seen": n.last_seen} for n in engine.neighbors()]}
