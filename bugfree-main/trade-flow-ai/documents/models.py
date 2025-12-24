import uuid

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    shipment_id = Column(UUID(as_uuid=True), ForeignKey("shipments.id"), nullable=False)
    uploaded_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    type = Column(String(50), nullable=False)
    file_name = Column(String(255), nullable=False)
    file_url = Column(Text, nullable=False)
    file_size = Column(Integer)
    mime_type = Column(String(100))

    extracted_data = Column(JSONB, default=dict)
    confidence_score = Column(Float, default=0.0)
    extraction_method = Column(String(100))
    needs_review = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    shipment = relationship("Shipment", back_populates="documents")


class ExtractionJob(Base):
    __tablename__ = "extraction_jobs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    document_id = Column(UUID(as_uuid=True), ForeignKey("documents.id"), nullable=False)

    status = Column(String(50), default="pending")
    error_message = Column(Text)
    attempts = Column(Integer, default=0)

    model_used = Column(String(100))
    processing_time_ms = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    document = relationship("Document")
