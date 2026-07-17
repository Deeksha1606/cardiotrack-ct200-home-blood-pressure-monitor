from fastapi import APIRouter
from app.services.staleness import find_stale_nodes

router = APIRouter(
    prefix="/staleness",
    tags=["Staleness"]
)


@router.get("/")
def check_staleness():
    return {
        "stale_nodes": find_stale_nodes()
    }