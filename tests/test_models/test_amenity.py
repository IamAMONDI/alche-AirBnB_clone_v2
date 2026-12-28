#!/usr/bin/python3
"""Unit tests for the Amenity model."""
from models.amenity import Amenity
from tests.test_models.test_base_model import test_basemodel


class test_Amenity(test_basemodel):
    """Tests for Amenity attributes."""

    def __init__(self, *args, **kwargs):
        """Initialize Amenity test metadata."""
        super().__init__(*args, **kwargs)
        self.name = "Amenity"
        self.value = Amenity

    def test_name2(self):
        """Test name attribute is a string."""
        new = self.value(name="Wifi")
        self.assertEqual(type(new.name), str)
