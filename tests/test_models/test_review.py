#!/usr/bin/python3
"""Unit tests for the Review model."""
import unittest
from models.review import Review
from tests.test_models.test_base_model import test_basemodel


class test_Review(test_basemodel):
    """Test cases for Review."""

    value = Review

    def test_attributes(self):
        """Every mapped attribute exists and accepts a value."""
        for name in ("text",
                     "place_id",
                     "user_id",):
            self.assertTrue(hasattr(Review, name), name)
            new = Review(**{name: "value"})
            self.assertEqual(getattr(new, name), "value")


if __name__ == "__main__":
    unittest.main()
