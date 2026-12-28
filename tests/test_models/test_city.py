#!/usr/bin/python3
"""Unit tests for the City model."""
from models.city import City
from tests.test_models.test_base_model import test_basemodel


class test_City(test_basemodel):
    """Tests for City attributes."""

    def __init__(self, *args, **kwargs):
        """Initialize City test metadata."""
        super().__init__(*args, **kwargs)
        self.name = "City"
        self.value = City

    def test_state_id(self):
        """Test state_id attribute is a string."""
        new = self.value(state_id="1", name="SF")
        self.assertEqual(type(new.state_id), str)

    def test_name(self):
        """Test name attribute is a string."""
        new = self.value(state_id="1", name="SF")
        self.assertEqual(type(new.name), str)
