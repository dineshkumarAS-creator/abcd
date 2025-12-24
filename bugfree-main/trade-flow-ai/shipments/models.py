import uuid

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Shipment(Base):
    __tablename__ = "shipments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    shipment_number = Column(String(50), unique=True, index=True, nullable=False)

    supplier_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    buyer_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    origin_port = Column(String(20), nullable=False)
    destination_port = Column(String(20), nullable=False)

    incoterm = Column(String(20))
    cargo_type = Column(String(50))
    container_type = Column(String(20))
    container_qty = Column(Integer, default=1)

    goods_description = Column(Text)
    hs_code = Column(String(20))

    gross_weight_kg = Column(Float)
    net_weight_kg = Column(Float)
    volume_cbm = Column(Float)
    total_packages = Column(Integer)
    package_type = Column(String(50))

    preferred_etd = Column(DateTime(timezone=True))
    preferred_eta = Column(DateTime(timezone=True))
    declared_value_usd = Column(Float)
    insurance_required = Column(Boolean, default=False)

    status = Column(String(50), default="draft")
    metadata_ = Column("metadata", JSONB, default=dict)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    quotes = relationship("Quote", back_populates="shipment")
    tracking_events = relationship("TrackingEvent", back_populates="shipment")
    documents = relationship("Document", back_populates="shipment")
