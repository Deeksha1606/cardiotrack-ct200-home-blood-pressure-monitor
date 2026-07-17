from app.database.database import SessionLocal
from app.models.models import Node


def is_stale(old_hash, new_hash):
    return old_hash != new_hash


def find_stale_nodes():
    db = SessionLocal()

    try:
        nodes = db.query(Node).all()
        stale = []

        # Compare nodes with the same heading
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                if nodes[i].heading == nodes[j].heading:
                    if is_stale(nodes[i].content_hash, nodes[j].content_hash):
                        stale.append({
                            "heading": nodes[i].heading,
                            "old_node_id": nodes[i].id,
                            "new_node_id": nodes[j].id,
                            "status": "Stale"
                        })

        return stale

    finally:
        db.close()