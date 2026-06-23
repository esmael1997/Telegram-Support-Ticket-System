from sqlalchemy import Column, Integer, String, Text
from app.db.models.base import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    message = Column(Text)
    status = Column(String, default="open")