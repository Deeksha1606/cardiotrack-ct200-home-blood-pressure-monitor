from fastapi import APIRouter

from app.services.ingestion import ingest_document

router = APIRouter()


@router.post("/ingest")
def ingest():

    total = ingest_document(
        "data/ct200_manual.md"
    )

    return {
        "message": "Document Imported",

        "total_nodes": total
    }