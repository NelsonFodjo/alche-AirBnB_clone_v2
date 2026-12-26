#!/usr/bin/python3
"""Defines the Amenity class for both DBStorage and FileStorage."""
import os
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from models.base_model import Base, BaseModel


class Amenity(BaseModel, Base):
    """Represents an Amenity in the AirBnB clone."""

    __tablename__ = "amenities"
    name = Column(String(128), nullable=False)

    if os.environ.get("HBNB_TYPE_STORAGE") == "db":
        place_amenities = relationship(
            "Place",
            secondary="place_amenity",
            viewonly=False,
        )
