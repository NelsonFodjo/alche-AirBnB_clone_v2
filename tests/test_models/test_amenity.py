#!/usr/bin/python3
"""Unit tests for the Amenity model."""
import unittest
from models.amenity import Amenity
from tests.test_models.test_base_model import test_basemodel


class test_Amenity(test_basemodel):
    """Test cases for Amenity."""

    value = Amenity

    def test_attributes(self):
        """Every mapped attribute exists and accepts a value."""
        for name in ("name",):
            self.assertTrue(hasattr(Amenity, name), name)
            new = Amenity(**{name: "value"})
            self.assertEqual(getattr(new, name), "value")


if __name__ == "__main__":
    unittest.main()
