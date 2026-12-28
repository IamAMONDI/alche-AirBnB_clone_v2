#!/usr/bin/python3
"""Unit tests for the Place model."""
import os
import unittest
from models.place import Place
from tests.test_models.test_base_model import test_basemodel


class test_Place(test_basemodel):
    """Tests for Place attributes."""

    def __init__(self, *args, **kwargs):
        """Initialize Place test metadata."""
        super().__init__(*args, **kwargs)
        self.name = "Place"
        self.value = Place

    def _sample(self):
        """Create a Place instance populated with typed attributes."""
        return self.value(
            city_id="1",
            user_id="1",
            name="Home",
            description="Nice",
            number_rooms=2,
            number_bathrooms=1,
            max_guest=4,
            price_by_night=100,
            latitude=37.77,
            longitude=-122.41,
        )

    def test_city_id(self):
        """Test city_id attribute is a string."""
        self.assertEqual(type(self._sample().city_id), str)

    def test_user_id(self):
        """Test user_id attribute is a string."""
        self.assertEqual(type(self._sample().user_id), str)

    def test_name(self):
        """Test name attribute is a string."""
        self.assertEqual(type(self._sample().name), str)

    def test_description(self):
        """Test description attribute is a string."""
        self.assertEqual(type(self._sample().description), str)

    def test_number_rooms(self):
        """Test number_rooms attribute is an integer."""
        self.assertEqual(type(self._sample().number_rooms), int)

    def test_number_bathrooms(self):
        """Test number_bathrooms attribute is an integer."""
        self.assertEqual(type(self._sample().number_bathrooms), int)

    def test_max_guest(self):
        """Test max_guest attribute is an integer."""
        self.assertEqual(type(self._sample().max_guest), int)

    def test_price_by_night(self):
        """Test price_by_night attribute is an integer."""
        self.assertEqual(type(self._sample().price_by_night), int)

    def test_latitude(self):
        """Test latitude attribute is a float."""
        self.assertEqual(type(self._sample().latitude), float)

    def test_longitude(self):
        """Test longitude attribute is a float."""
        self.assertEqual(type(self._sample().longitude), float)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     'FileStorage only')
    def test_amenity_ids(self):
        """Test amenity_ids attribute is a list in FileStorage."""
        self.assertEqual(type(self.value().amenity_ids), list)
