#!/usr/bin/python3
"""Unit tests for the User model."""
import unittest
from models.user import User
from tests.test_models.test_base_model import test_basemodel


class test_User(test_basemodel):
    """Test cases for User."""

    value = User

    def test_attributes(self):
        """Every mapped attribute exists and accepts a value."""
        for name in ("email",
                     "password",
                     "first_name",
                     "last_name",):
            self.assertTrue(hasattr(User, name), name)
            new = User(**{name: "value"})
            self.assertEqual(getattr(new, name), "value")


if __name__ == "__main__":
    unittest.main()
