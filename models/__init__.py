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
