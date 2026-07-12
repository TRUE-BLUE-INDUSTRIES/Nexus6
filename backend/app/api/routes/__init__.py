from fastapi import APIRouter

from app.api.routes import nodes as nodes_routes
from app.api.routes import nexus as nexus_routes

router = APIRouter()
router.include_router(nodes_routes.router)
router.include_router(nexus_routes.router)
