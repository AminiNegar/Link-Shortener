from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()
class URL(Base) :
    __tablename__ = 'links'
    id = Column(Integer,primary_key=True,index=True)
    original_url = Column(String,nullable=False)
    short_code = Column(String,unique=True,index=True)
    created_at = Column(DateTime,default=datetime.utcnow)

class Click(Base) :
    __tablename__ = "clicks"

    id = Column(Integer, primary_key=True, index=True)
    link_id = Column(Integer, ForeignKey("links.id")) # اتصال به جدول اصلی
    timestamp = Column(DateTime, default=datetime.utcnow)
    ip_address = Column(String)
    user_agent = Column(String)
    country = Column(String, nullable=True)

def encode_id(id_num : int) -> str :
    characters = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    base = len(characters)
    ret = []
    while id_num > 0:
        val = id_num % base
        ret.append(characters[val])
        id_num = id_num // base
    return "".join(reversed(ret))

