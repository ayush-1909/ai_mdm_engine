# app/models/record.py
import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class GoldenRecord(Base):
    __tablename__ = "golden_records"

    id = Column(String, primary_key=True, default=generate_uuid)
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    email = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationship to source records
    # "cascade" ensures if a Golden Record is deleted, its Source Records are handled properly
    source_records = relationship("SourceRecord", back_populates="golden_record", cascade="all, delete-orphan")


class SourceRecord(Base):
    __tablename__ = "source_records"

    id = Column(String, primary_key=True, default=generate_uuid)
    source_system = Column(String, nullable=False)  # e.g., 'CRM', 'ERP', 'Manual'
    
    # Raw Data
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    email = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    
    # Foreign Key linking to the Golden Record
    golden_record_id = Column(String, ForeignKey("golden_records.id"), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship back to golden record
    golden_record = relationship("GoldenRecord", back_populates="source_records")