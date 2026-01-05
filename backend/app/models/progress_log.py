from sqlalchemy import Column, Integer, ForeignKey, Text, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class ProgressLog(Base):
    __tablename__ = "progress_logs"

    id = Column(Integer, primary_key=True)
    roadmap_id = Column(Integer, ForeignKey("roadmaps.id"))

    status = Column(Text)  # completed / pending / blocked
    notes = Column(Text)

    logged_at = Column(DateTime(timezone=True), server_default=func.now())
