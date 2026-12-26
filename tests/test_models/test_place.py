#!/usr/bin/python3
"""Unit tests for the Place model."""
import unittest
from models.place import Place
from tests.test_models.test_base_model import test_basemodel


class test_Place(test_basemodel):
    """Test cases for Place."""

    value = Place

    def test_attributes(self):
        """Every mapped attribute exists and accepts a value."""
        for name in ("city_id",
                     "user_id",
                     "name",
                     "description",
                     "number_rooms",
                     "number_bathrooms",
                     "max_guest",
                     "price_by_night",
                     "latitude",
                     "longitude",):
            self.assertTrue(hasattr(Place, name), name)
            new = Place(**{name: "value"})
            self.assertEqual(getattr(new, name), "value")


if __name__ == "__main__":
    unittest.main()
