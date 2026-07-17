from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.models import Selection, SelectionNode

router = APIRouter(
    prefix="/selection",
    tags=["Selection"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/create")
def create_selection(
        name: str,
        node_ids: list[int],
        db: Session = Depends(get_db)
):

    selection = Selection(name=name)

    db.add(selection)

    db.commit()

    db.refresh(selection)

    for node_id in node_ids:

        db.add(

            SelectionNode(

                selection_id=selection.id,

                node_id=node_id,

                version_id=1

            )

        )

    db.commit()

    return {
        "selection_id": selection.id,
        "nodes_added": len(node_ids)
    }


@router.get("/{selection_id}")
def get_selection(selection_id: int,
                  db: Session = Depends(get_db)):

    selection = db.query(Selection).filter(
        Selection.id == selection_id
    ).first()

    if not selection:
        raise HTTPException(
            status_code=404,
            detail="Selection not found"
        )

    nodes = db.query(SelectionNode).filter(
        SelectionNode.selection_id == selection.id
    ).all()

    return {
        "selection": selection.name,
        "node_count": len(nodes),
        "nodes": nodes
    }


@router.delete("/{selection_id}")
def delete_selection(
        selection_id: int,
        db: Session = Depends(get_db)
):

    db.query(SelectionNode).filter(
        SelectionNode.selection_id == selection_id
    ).delete()

    db.query(Selection).filter(
        Selection.id == selection_id
    ).delete()

    db.commit()

    return {
        "message": "Selection deleted"
    }