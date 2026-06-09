from sqlalchemy import Column, String, Integer,Float
from app.database import Base

class Doctor(Base):
    __tablename__ = 'doctors'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    specialization = Column(String(100))
    experience = Column(Integer)
    city = Column(String(100))
    fees = Column(Integer)
    rating = Column(Float)