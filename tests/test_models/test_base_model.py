#!/usr/bin/python3
"""Unit tests for BaseModel."""
import os
import unittest
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel attributes and methods."""

    def test_instantiation(self):
        """Test id, created_at, and updated_at on instantiation."""
        b1 = BaseModel()
        b2 = BaseModel()
        self.assertNotEqual(b1.id, b2.id)
        self.assertIsInstance(b1.created_at, datetime)
        self.assertIsInstance(b1.updated_at, datetime)

    def test_to_dict_removes_sa_state(self):
        """Test to_dict includes __class__ and omits _sa_instance_state."""
        b = BaseModel()
        b._sa_instance_state = "dummy_state"
        d = b.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertNotIn("_sa_instance_state", d)

    @unittest.skipIf(
        os.environ.get("HBNB_TYPE_STORAGE") == "db",
        "FileStorage-specific JSON persistence check",
    )
    def test_save_creates_file_json(self):
        """Test save writes file.json in FileStorage mode."""
        b = BaseModel()
        b.save()
        self.assertTrue(os.path.exists("file.json"))
        if os.path.exists("file.json"):
            os.remove("file.json")

    @unittest.skipIf(
        os.environ.get("HBNB_TYPE_STORAGE") != "db",
        "DBStorage-specific ORM attribute check",
    )
    def test_db_columns_present(self):
        """Test BaseModel SQLAlchemy columns exist in DBStorage mode."""
        self.assertTrue(hasattr(BaseModel, "id"))
        self.assertTrue(hasattr(BaseModel, "created_at"))
        self.assertTrue(hasattr(BaseModel, "updated_at"))


if __name__ == "__main__":
    unittest.main()
