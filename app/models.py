from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .db import Base
from sqlalchemy import Text

class Request(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    request_id = Column(String, unique=True, index=True)
    file_name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    avg_conf = Column(Float)

    items = relationship("Item", back_populates="request")


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    request_id = Column(Integer, ForeignKey("requests.id"))
    text = Column(String)
    conf = Column(Float)
    status = Column(String)
    error_tags = Column(String)

    request = relationship("Request", back_populates="items")


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id"))
    corrected_text = Column(Text)
    reviewer = Column(String)
    reviewed_at = Column(DateTime, default=datetime.utcnow)
    reason_tag = Column(String)