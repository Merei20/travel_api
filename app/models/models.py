from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.core.db import Base


class Agency(Base):
    __tablename__ = "agency"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    country = Column(String, nullable=False)
    established_year = Column(Integer, nullable=False)

    tours = relationship("Tour", back_populates="agency")


class Tour(Base):
    __tablename__ = "tour"

    id = Column(Integer, primary_key=True, index=True)
    destination = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    agency_id = Column(Integer, ForeignKey("agency.id"), nullable=False)

    agency = relationship("Agency", back_populates="tours")