from datetime import datetime

from sqlalchemy import CheckConstraint, Column, DateTime, Float, Integer, String, Text

from app.infrastructure.database import Base


class TimeEntry(Base):
    """Time entry model for tracking project time spent"""

    __tablename__ = "time_entries"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    hours = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        CheckConstraint("hours > 0", name="ck_time_entries_hours_positive"),
    )


