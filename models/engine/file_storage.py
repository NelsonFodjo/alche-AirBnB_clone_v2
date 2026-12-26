#!/usr/bin/python3
"""Defines the FileStorage class for JSON file persistence."""
import json
import os
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class FileStorage:
    """Serializes and deserializes model instances to/from a JSON file."""

    __file_path = "file.json"
    __objects = {}
    CLASSES = {
        "BaseModel": BaseModel,
        "User": User,
        "State": State,
        "City": City,
        "Amenity": Amenity,
        "Place": Place,
        "Review": Review,
    }

    def all(self, cls=None):
        """Return dictionary of __objects, optionally filtered by cls."""
        if cls is None:
            return self.__objects
        cls_name = cls if isinstance(cls, str) else cls.__name__
        return {
            key: obj for key, obj in self.__objects.items()
            if obj.__class__.__name__ == cls_name
        }

    def new(self, obj):
        """Add obj to __objects under key <ClassName>.<id>."""
        if obj is not None:
            key = "{}.{}".format(obj.__class__.__name__, obj.id)
            self.__objects[key] = obj

    def save(self):
        """Serialize __objects to __file_path."""
        serialized = {}
        for key, obj in self.__objects.items():
            serialized[key] = obj.to_dict()
        with open(self.__file_path, "w", encoding="utf-8") as f:
            json.dump(serialized, f)

    def reload(self):
        """Deserialize __file_path into __objects if the file exists."""
        if not os.path.exists(self.__file_path):
            return
        try:
            with open(self.__file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, OSError):
            return

        self.__objects.clear()
        for key, obj_dict in data.items():
            cls_name = obj_dict.get("__class__")
            cls = self.CLASSES.get(cls_name)
            if cls is not None:
                self.__objects[key] = cls(**obj_dict)

    def close(self):
        """Reload objects from the JSON file."""
        self.reload()

    def delete(self, obj=None):
        """Delete obj from __objects if present and save changes."""
        if obj is None:
            return
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        if key in self.__objects:
            del self.__objects[key]
            self.save()
