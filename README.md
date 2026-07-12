# Nexus 6 — Planetary Mesh Radio Network

Offline-first mesh control plane for software-defined radio nodes. REST API for node registry and simulated mesh forwarding.

## Stack
- Backend: FastAPI + SQLite
- Frontend: React + Vite
- Mesh: in-memory simulator with forwarding/ttl

## Quick Start
```powershell
cd C:\Users\TBI-Admin\Nexus6
scripts\start_backend.bat
scripts\start_frontend.bat
```

## API
- `GET /`
- `GET /api/health`
- `POST /api/nodes`
- `GET /api/nodes`
- `GET /api/nodes/{id}`
- `POST /api/mesh/send`
- `GET /api/mesh/neighbors`
