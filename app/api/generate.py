from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.models import Node
from app.services.llm import generate_test_cases
from app.models.models import GeneratedTestCase

router = APIRouter(
    prefix="/generate",
    tags=["Generation"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{node_id}")
def generate(node_id: int, db: Session = Depends(get_db)):
    # Fetch the node from the database
    node = db.query(Node).filter(Node.id == node_id).first()

    if not node:
        raise HTTPException(
            status_code=404,
            detail="Node not found"
        )

    # Generate test cases using Gemini
    test_cases = generate_test_cases(node.body)
    for tc in test_cases:
        db_test_case = GeneratedTestCase(
        node_id=node.id,
        title=tc["title"],
        steps=tc["steps"],
        expected_result=tc["expected_result"]
    )

    db.add(db_test_case)

    db.commit()

    return {
        "node_id": node.id,
        "heading": node.heading,
        "test_cases": test_cases
    }