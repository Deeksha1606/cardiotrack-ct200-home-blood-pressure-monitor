from fastapi import APIRouter

from app.services.versioning import compare_documents

router = APIRouter(
    prefix="/version",
    tags=["Versioning"]
)


@router.get("/compare")
def compare():

    changes = compare_documents(

        "data/ct200_manual.md",

        "data/ct200_manual_v2.md"

    )

    return {

        "total_changes": len(changes),

        "changes": changes

    }