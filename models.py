from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

class OperationalInput(Base):
    __tablename__ = "operational_inputs"

    id = Column(Integer, primary_key=True)
    raw_text = Column(String)
    category = Column(String)
    tags = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
