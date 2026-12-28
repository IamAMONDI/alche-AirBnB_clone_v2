#!/usr/bin/python3
"""Unit tests for the State model."""
from models.state import State
from tests.test_models.test_base_model import test_basemodel


class test_state(test_basemodel):
    """Tests for State attributes."""

    def __init__(self, *args, **kwargs):
        """Initialize State test metadata."""
        super().__init__(*args, **kwargs)
        self.name = "State"
        self.value = State

    def test_name3(self):
        """Test name attribute is a string."""
        new = self.value(name="California")
        self.assertEqual(type(new.name), str)
