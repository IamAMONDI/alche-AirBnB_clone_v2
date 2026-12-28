#!/usr/bin/python3
"""Unit tests for the Review model."""
from models.review import Review
from tests.test_models.test_base_model import test_basemodel


class test_review(test_basemodel):
    """Tests for Review attributes."""

    def __init__(self, *args, **kwargs):
        """Initialize Review test metadata."""
        super().__init__(*args, **kwargs)
        self.name = "Review"
        self.value = Review

    def test_place_id(self):
        """Test place_id attribute is a string."""
        new = self.value(place_id="1", user_id="1", text="Great")
        self.assertEqual(type(new.place_id), str)

    def test_user_id(self):
        """Test user_id attribute is a string."""
        new = self.value(place_id="1", user_id="1", text="Great")
        self.assertEqual(type(new.user_id), str)

    def test_text(self):
        """Test text attribute is a string."""
        new = self.value(place_id="1", user_id="1", text="Great")
        self.assertEqual(type(new.text), str)
