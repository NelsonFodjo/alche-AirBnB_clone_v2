#!/usr/bin/python3
"""Unit tests for the City model."""
import unittest
from models.city import City
from tests.test_models.test_base_model import test_basemodel


class test_City(test_basemodel):
    """Test cases for City."""

    value = City

    def test_attributes(self):
        """Every mapped attribute exists and accepts a value."""
        for name in ("name",
                     "state_id",):
            self.assertTrue(hasattr(City, name), name)
            new = City(**{name: "value"})
            self.assertEqual(getattr(new, name), "value")


if __name__ == "__main__":
    unittest.main()
