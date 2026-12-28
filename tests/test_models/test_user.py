#!/usr/bin/python3
"""Unit tests for the User model."""
from models.user import User
from tests.test_models.test_base_model import test_basemodel


class test_User(test_basemodel):
    """Tests for User attributes."""

    def __init__(self, *args, **kwargs):
        """Initialize User test metadata."""
        super().__init__(*args, **kwargs)
        self.name = "User"
        self.value = User

    def _sample(self):
        """Create a User instance populated with string attributes."""
        return self.value(
            first_name="A",
            last_name="B",
            email="a@b.c",
            password="pwd",
        )

    def test_first_name(self):
        """Test first_name attribute is a string."""
        self.assertEqual(type(self._sample().first_name), str)

    def test_last_name(self):
        """Test last_name attribute is a string."""
        self.assertEqual(type(self._sample().last_name), str)

    def test_email(self):
        """Test email attribute is a string."""
        self.assertEqual(type(self._sample().email), str)

    def test_password(self):
        """Test password attribute is a string."""
        self.assertEqual(type(self._sample().password), str)
