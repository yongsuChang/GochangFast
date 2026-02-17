from sqlalchemy import Column, Integer, String, Text, Boolean
from database import Base

class Content(Base):
    __tablename__ = "content"

    id = Column(Integer, primary_key=True, index=True)
    number = Column(String(255))
    title = Column(String(255))
    writedate = Column(String(255))
    writer = Column(String(255))
    count = Column(String(255))
    recommend = Column(String(255))
    replycount = Column(String(255))
    content = Column(Text)
    picture = Column(String(255))
    is_deleted = Column(Boolean, default=False)

class Reply(Base):
    __tablename__ = "reply"

    id = Column(Integer, primary_key=True, index=True)
    writedate = Column(String(255))
    writer = Column(String(255))
    content = Column(Text)
    isrereply = Column(String(255))
    indexincontent = Column(String(255))
    contentid = Column(Integer)
