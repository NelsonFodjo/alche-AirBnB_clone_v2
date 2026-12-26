#!/usr/bin/python3
"""Unit tests for BaseModel, reused by the tests of every model."""
import unittest
from datetime import datetime
from unittest.mock import patch
import models
from models.base_model import BaseModel


class test_basemodel(unittest.TestCase):
    """Behaviour shared by all models, whatever the storage engine."""

    value = BaseModel

    def test_default(self):
        """A new instance has the expected class."""
        self.assertIs(type(self.value()), self.value)

    def test_unique_id(self):
        """Two instances get different string ids."""
        first, second = self.value(), self.value()
        self.assertIsInstance(first.id, str)
        self.assertNotEqual(first.id, second.id)

    def test_timestamps(self):
        """Creation and update times are datetime objects."""
        new = self.value()
        self.assertIsInstance(new.created_at, datetime)
        self.assertIsInstance(new.updated_at, datetime)

    def test_kwargs(self):
        """An instance can be rebuilt from its dictionary."""
        new = self.value()
        copy = self.value(**new.to_dict())
        self.assertEqual(copy.id, new.id)
        self.assertEqual(copy.created_at, new.created_at)
        self.assertIsNot(copy, new)

    def test_to_dict(self):
        """The dictionary names the class and hides SQLAlchemy state."""
        result = self.value().to_dict()
        self.assertEqual(result["__class__"], self.value.__name__)
        self.assertIsInstance(result["created_at"], str)
        self.assertNotIn("_sa_instance_state", result)

    def test_str(self):
        """The string form starts with the class name and id."""
        new = self.value()
        prefix = "[{}] ({})".format(self.value.__name__, new.id)
        self.assertTrue(str(new).startswith(prefix))

    def test_save(self):
        """Saving registers the instance and commits it."""
        new = self.value()
        before = new.updated_at
        with patch.object(models.storage, "new") as add:
            with patch.object(models.storage, "save") as commit:
                new.save()
        add.assert_called_once_with(new)
        commit.assert_called_once_with()
        self.assertGreaterEqual(new.updated_at, before)


if __name__ == "__main__":
    unittest.main()
