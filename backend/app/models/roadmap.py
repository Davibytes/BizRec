from sqlalchemy import Column, Integer, ForeignKey, Text, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Roadmap(Base):
    __tablename__ = "roadmaps"

    id = Column(Integer, primary_key=True)
    recommendation_id = Column(Integer, ForeignKey("recommendations.id"))

    phase = Column(Text)  # e.g. Validation, Launch, Scaling
    actions = Column(Text)
    timeline = Column(Text)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    recommendation = relationship("Recommendation", backref="roadmaps")
