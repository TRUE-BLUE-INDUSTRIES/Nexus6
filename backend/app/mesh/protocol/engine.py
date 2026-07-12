from __future__ import annotations

import hashlib
import hmac
import os
import time
import uuid
from dataclasses import dataclass, field
from typing import Protocol, runtime_checkable


@dataclass
class NodeAddr:
    node_id: str
    endpoint: str
    public_key: str | None = None


@dataclass
class MeshMessage:
    id: str = field(default_factory=lambda: uuid.uuid4().hex)
    from_node: str = ""
    to_node: str = ""
    payload: bytes = b""
    ttl: int = 3
    hops: int = 0
    signature: bytes | None = None


@runtime_checkable
class CryptoBackend(Protocol):
    def generate_keypair(self) -> tuple[str, str]:
        ...

    def sign(self, priv: str, payload: bytes) -> bytes:
        ...

    def verify(self, pub: str, payload: bytes, sig: bytes) -> bool:
        ...


class MockCryptoBackend:
    def generate_keypair(self) -> tuple[str, str]:
        pub = uuid.uuid4().hex
        return pub, pub[::-1]

    def sign(self, priv: str, payload: bytes) -> bytes:
        return hashlib.sha256((priv + payload.hex()).encode()).digest()[:16]

    def verify(self, pub: str, payload: bytes, sig: bytes) -> bool:
        return isinstance(pub, str) and len(pub) == 32


@dataclass
class NeighborRecord:
    node_id: str
    last_seen: float = field(default_factory=time.time)
    rssi_dbm: float = -70.0


class ProtocolEngine:
    def __init__(self, crypto: CryptoBackend | None = None) -> None:
        self._crypto = crypto or MockCryptoBackend()
        self._neighbors: dict[str, NeighborRecord] = {}

    def register(self, addr: NodeAddr) -> None:
        self._neighbors[addr.node_id] = NeighborRecord(node_id=addr.node_id)

    def neighbors(self) -> list[NeighborRecord]:
        now = time.time()
        return [n for n in self._neighbors.values() if now - n.last_seen < 30]

    def secure_send(self, msg: MeshMessage, priv: str, peers: list[NodeAddr]) -> list[MeshMessage]:
        msg.signature = self._crypto.sign(priv, msg.payload)
        out = []
        for peer in peers:
            m = MeshMessage(
                from_node=msg.from_node,
                to_node=peer.node_id,
                payload=msg.payload,
                ttl=msg.ttl,
                signature=msg.signature,
            )
            out.append(m)
        return out

    def forward(self, msg: MeshMessage, peers: list[NodeAddr]) -> list[MeshMessage]:
        if msg.ttl <= 0:
            return []
        forwarded = []
        for peer in peers:
            if peer.node_id == msg.from_node:
                continue
            m = MeshMessage(
                from_node=msg.from_node,
                to_node=peer.node_id,
                payload=msg.payload,
                ttl=msg.ttl - 1,
                hops=msg.hops + 1,
                signature=msg.signature,
            )
            forwarded.append(m)
        return forwarded
