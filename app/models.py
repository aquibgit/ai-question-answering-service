from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, Text
from sqlalchemy.dialects.postgresql import JSONB

Base = declarative_base()

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    embedding = Column(JSONB, nullable=False)