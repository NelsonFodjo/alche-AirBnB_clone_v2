#!/usr/bin/python3
"""Defines the City class for both DBStorage and FileStorage."""
import os
from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.orm import relationship
from models.base_model import Base, BaseModel


class City(BaseModel, Base):
    """Represents a City in the AirBnB clone."""

    __tablename__ = "cities"
    name = Column(String(128), nullable=False)
    state_id = Column(String(60), ForeignKey("states.id"), nullable=False)

    if os.environ.get("HBNB_TYPE_STORAGE") == "db":
        places = relationship(
            "Place",
            backref="cities",
            cascade="all, delete, delete-orphan",
        )
