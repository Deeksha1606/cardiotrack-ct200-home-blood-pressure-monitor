from app.database.database import SessionLocal
from app.models.models import Document, DocumentVersion, Node

from app.services.parser import parse_markdown


def ingest_document(filepath):

    db = SessionLocal()

    document = Document(
        name="CT200 Manual"
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    version = DocumentVersion(
        version=1,
        document_id=document.id
    )

    db.add(version)
    db.commit()
    db.refresh(version)

    heading_map = {}

    parsed_nodes = parse_markdown(filepath)

    for item in parsed_nodes:

        parent = None

        if item["parent"]:
            parent = heading_map.get(item["parent"])

        node = Node(
            logical_id=item["heading"],

            heading=item["heading"],

            level=item["level"],

            body=item["body"],

            content_hash=item["hash"],

            parent_id=parent,

            version_id=version.id
        )

        db.add(node)

        db.commit()

        db.refresh(node)

        heading_map[item["heading"]] = node.id

    db.close()

    return len(parsed_nodes)