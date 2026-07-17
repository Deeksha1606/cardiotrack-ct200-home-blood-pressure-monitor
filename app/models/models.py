from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    versions = relationship("DocumentVersion", back_populates="document")


class DocumentVersion(Base):
    __tablename__ = "document_versions"

    id = Column(Integer, primary_key=True, index=True)
    version = Column(Integer, nullable=False)

    document_id = Column(Integer, ForeignKey("documents.id"))

    created_at = Column(DateTime, default=datetime.utcnow)

    document = relationship("Document", back_populates="versions")
    nodes = relationship("Node", back_populates="version")


class Node(Base):
    __tablename__ = "nodes"

    id = Column(Integer, primary_key=True, index=True)

    logical_id = Column(String)

    heading = Column(String)

    level = Column(Integer)

    body = Column(Text)

    content_hash = Column(String)

    parent_id = Column(Integer, ForeignKey("nodes.id"), nullable=True)

    version_id = Column(Integer, ForeignKey("document_versions.id"))

    version = relationship("DocumentVersion", back_populates="nodes")

    parent = relationship(
        "Node",
        remote_side=[id],
        backref="children"
    )


class Selection(Base):
    __tablename__ = "selections"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class SelectionNode(Base):
    __tablename__ = "selection_nodes"

    id = Column(Integer, primary_key=True, index=True)

    selection_id = Column(Integer, ForeignKey("selections.id"))

    node_id = Column(Integer, ForeignKey("nodes.id"))

    version_id = Column(Integer, ForeignKey("document_versions.id"))
class GeneratedTestCase(Base):
    __tablename__ = "generated_test_cases"

    id = Column(Integer, primary_key=True, index=True)
    node_id = Column(Integer, ForeignKey("nodes.id"))
    title = Column(String, nullable=False)
    steps = Column(Text, nullable=False)
    expected_result = Column(Text, nullable=False)