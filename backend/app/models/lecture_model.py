from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base

class Lecture(Base):
    __tablename__ = "lectures"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String(255))
    audio_path = Column(String(500))
    transcript = Column(Text)
    summary = Column(Text)
    key_points = Column(JSON, nullable=True)  # Array of key point strings
    flashcards = Column(JSON, nullable=True)  # Array of {question, answer} objects
    quiz = Column(JSON, nullable=True)  # Array of {question, options, correct_answer} objects
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", backref="lectures")
