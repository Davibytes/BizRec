from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.core.database import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))

    skills = Column(Text)
    hobbies = Column(Text)
    interests = Column(Text)
    business_goals = Column(Text)

    user = relationship("User", backref="profile")
