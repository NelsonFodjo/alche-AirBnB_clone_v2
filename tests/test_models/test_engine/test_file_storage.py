#!/usr/bin/python3
"""Unit tests for FileStorage."""
import os
import unittest
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.state import State


@unittest.skipIf(
    os.environ.get("HBNB_TYPE_STORAGE") == "db",
    "Skipped when HBNB_TYPE_STORAGE is db",
)
class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage all, new, save, reload, and delete."""

    def setUp(self):
        """Reset FileStorage state before each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")
        FileStorage._FileStorage__objects.clear()
        self.fs = FileStorage()

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")
        FileStorage._FileStorage__objects.clear()

    def test_all_and_delete(self):
        """Test filtering all(State) and deleting an object."""
        s = State(name="California")
        self.fs.new(s)
        self.fs.save()
        self.assertIn("State.{}".format(s.id), self.fs.all(State))
        self.fs.delete(s)
        self.assertNotIn("State.{}".format(s.id), self.fs.all(State))
        self.fs.delete(None)

    def test_reload(self):
        """Test reload restores saved instances from JSON."""
        m = BaseModel(name="ReloadTest")
        self.fs.new(m)
        self.fs.save()
        FileStorage._FileStorage__objects.clear()
        self.fs.reload()
        self.assertIn("BaseModel.{}".format(m.id), self.fs.all())


if __name__ == "__main__":
    unittest.main()
