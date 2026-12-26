#!/usr/bin/python3
"""Unit tests for the State model."""
import unittest
from models.state import State
from tests.test_models.test_base_model import test_basemodel


class test_State(test_basemodel):
    """Test cases for State."""

    value = State

    def test_attributes(self):
        """Every mapped attribute exists and accepts a value."""
        for name in ("name",):
            self.assertTrue(hasattr(State, name), name)
            new = State(**{name: "value"})
            self.assertEqual(getattr(new, name), "value")


if __name__ == "__main__":
    unittest.main()
