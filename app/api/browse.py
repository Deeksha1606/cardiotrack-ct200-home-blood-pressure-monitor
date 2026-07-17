from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database.database import SessionLocal
from app.models.models import Node

router = APIRouter(prefix="/browse", tags=["Browse"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/sections")
def get_sections(db: Session = Depends(get_db)):
    sections = db.query(Node).filter(Node.level == 1).all()

    return [
        {
            "id": section.id,
            "heading": section.heading,
            "level": section.level
        }
        for section in sections
    ]


@router.get("/node/{node_id}")
def get_node(node_id: int, db: Session = Depends(get_db)):
    node = db.query(Node).filter(Node.id == node_id).first()

    if not node:
        raise HTTPException(status_code=404, detail="Node not found")

    return {
        "id": node.id,
        "heading": node.heading,
        "level": node.level,
        "body": node.body,
        "content_hash": node.content_hash,
        "parent_id": node.parent_id,
        "version_id": node.version_id
    }


@router.get("/search")
def search_nodes(q: str, db: Session = Depends(get_db)):
    results = db.query(Node).filter(
        or_(
            Node.heading.ilike(f"%{q}%"),
            Node.body.ilike(f"%{q}%")
        )
    ).all()

    return [
        {
            "id": node.id,
            "heading": node.heading,
            "level": node.level
        }
        for node in results
    ]