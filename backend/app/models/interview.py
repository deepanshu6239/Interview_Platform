from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.sql import func

from app.database.base import Base


class Interview(Base):
    __tablename__ = "interviews"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(150), nullable=False)

    description = Column(Text, nullable=True)

    interviewer_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    candidate_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    scheduled_at = Column(DateTime(timezone=True), nullable=False)

    duration_minutes = Column(Integer, default=60, nullable=False)

    status = Column(String(20), default="scheduled", nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )