from sqlalchemy import Column, String, Integer
from app.db.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True, index=True)
    filename = Column(String)
    status = Column(String)
    result = Column(String, nullable=True)
    progress = Column(Integer, default=0)
