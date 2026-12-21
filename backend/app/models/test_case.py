from sqlalchemy import Column, Integer, Text, Boolean, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy import DateTime

from app.database.base import Base


class TestCase(Base):
    __tablename__ = "test_cases"

    id = Column(Integer, primary_key=True, index=True)

    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        nullable=False
    )

    input_data = Column(Text, nullable=False)
    expected_output = Column(Text, nullable=False)

    is_hidden = Column(Boolean, default=False, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )