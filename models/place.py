#!/usr/bin/python3
"""Defines the Place class for both DBStorage and FileStorage."""
import os
from sqlalchemy import Column, Float, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship
from models.base_model import Base, BaseModel

place_amenity = Table(
    "place_amenity",
    Base.metadata,
    Column(
        "place_id",
        String(60),
        ForeignKey("places.id"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        "amenity_id",
        String(60),
        ForeignKey("amenities.id"),
        primary_key=True,
        nullable=False,
    ),
)


class Place(BaseModel, Base):
    """Represents a Place in the AirBnB clone."""

    __tablename__ = "places"
    city_id = Column(String(60), ForeignKey("cities.id"), nullable=False)
    user_id = Column(String(60), ForeignKey("users.id"), nullable=False)
    name = Column(String(128), nullable=False)
    description = Column(String(1024), nullable=True)
    number_rooms = Column(Integer, nullable=False, default=0)
    number_bathrooms = Column(Integer, nullable=False, default=0)
    max_guest = Column(Integer, nullable=False, default=0)
    price_by_night = Column(Integer, nullable=False, default=0)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    amenity_ids = []

    if os.environ.get("HBNB_TYPE_STORAGE") == "db":
        reviews = relationship(
            "Review",
            backref="place",
            cascade="all, delete, delete-orphan",
        )
        amenities = relationship(
            "Amenity",
            secondary=place_amenity,
            viewonly=False,
        )
    else:
        @property
        def reviews(self):
            """Return list of Review instances with place_id == self.id."""
            from models import storage
            from models.review import Review

            return [
                rev for rev in storage.all(Review).values()
                if rev.place_id == self.id
            ]

        @property
        def amenities(self):
            """Return list of Amenity instances matching self.amenity_ids."""
            from models import storage
            from models.amenity import Amenity

            return [
                amen for amen in storage.all(Amenity).values()
                if amen.id in self.amenity_ids
            ]

        @amenities.setter
        def amenities(self, obj):
            """Append Amenity.id to amenity_ids if obj is an Amenity."""
            from models.amenity import Amenity

            if isinstance(obj, Amenity) and obj.id not in self.amenity_ids:
                self.amenity_ids.append(obj.id)
