#!/usr/bin/python3
"""Defines the BaseModel class for SQLAlchemy ORM and FileStorage."""
import uuid
from datetime import datetime
from sqlalchemy import Column, DateTime, String
from sqlalchemy.ext.declarative import declarative_base
import models

Base = declarative_base()


class BaseModel:
    """Base class providing common columns and methods for model classes."""

    id = Column(String(60), primary_key=True, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __init__(self, *args, **kwargs):
        """Initialize a new BaseModel instance from kwargs or defaults."""
        time_fmt = "%Y-%m-%dT%H:%M:%S.%f"
        self.id = str(uuid.uuid4())
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

        if kwargs:
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                if (
                    key in ("created_at", "updated_at")
                    and isinstance(value, str)
                ):
                    value = datetime.strptime(value, time_fmt)
                setattr(self, key, value)

    def __str__(self):
        """Return the string representation of the BaseModel instance."""
        clean_dict = {
            k: v for k, v in self.__dict__.items() if k != "_sa_instance_state"
        }
        return "[{}] ({}) {}".format(
            self.__class__.__name__, self.id, clean_dict
        )

    def save(self):
        """Update updated_at, register with storage, and persist changes."""
        self.updated_at = datetime.utcnow()
        models.storage.new(self)
        models.storage.save()

    def to_dict(self):
        """Return a dictionary representation without _sa_instance_state."""
        obj_dict = self.__dict__.copy()
        obj_dict.pop("_sa_instance_state", None)
        obj_dict["__class__"] = self.__class__.__name__
        if isinstance(self.created_at, datetime):
            obj_dict["created_at"] = self.created_at.isoformat()
        if isinstance(self.updated_at, datetime):
            obj_dict["updated_at"] = self.updated_at.isoformat()
        return obj_dict

    def delete(self):
        """Delete the current instance from storage."""
        models.storage.delete(self)
