#!/usr/bin/python3
"""Initializes the models package and selects the storage engine."""
import os

storage_type = os.environ.get("HBNB_TYPE_STORAGE")

if storage_type == "db":
    from models.engine.db_storage import DBStorage
    storage = DBStorage()
else:
    from models.engine.file_storage import FileStorage
    storage = FileStorage()

storage.reload()

from models.base_model import BaseModel  # noqa: E402,F401
from models.user import User  # noqa: E402,F401
from models.state import State  # noqa: E402,F401
from models.city import City  # noqa: E402,F401
from models.amenity import Amenity  # noqa: E402,F401
from models.place import Place  # noqa: E402,F401
from models.review import Review  # noqa: E402,F401
