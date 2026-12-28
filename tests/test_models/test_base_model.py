#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
import datetime
import json
import os
import time
import unittest
from models.base_model import BaseModel


class test_basemodel(unittest.TestCase):
    """Tests for BaseModel attributes and methods."""

    def __init__(self, *args, **kwargs):
        """Initialize test metadata."""
        super().__init__(*args, **kwargs)
        self.name = 'BaseModel'
        self.value = BaseModel

    def setUp(self):
        """Set up test environment."""
        pass

    def tearDown(self):
        """Remove file.json after each test."""
        try:
            os.remove('file.json')
        except Exception:
            pass

    def test_default(self):
        """Test default instantiation type."""
        i = self.value()
        self.assertEqual(type(i), self.value)

    def test_kwargs(self):
        """Test instantiation from kwargs produces a distinct object."""
        i = self.value()
        copy = i.to_dict()
        new = BaseModel(**copy)
        self.assertFalse(new is i)

    def test_kwargs_int(self):
        """Test non-string keyword argument key raises TypeError."""
        i = self.value()
        copy = i.to_dict()
        copy.update({1: 2})
        with self.assertRaises(TypeError):
            BaseModel(**copy)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     'FileStorage only')
    def test_save(self):
        """Testing save in FileStorage mode."""
        i = self.value()
        i.save()
        key = self.name + "." + i.id
        with open('file.json', 'r') as f:
            j = json.load(f)
            self.assertEqual(j[key], i.to_dict())

    def test_str(self):
        """Test string representation omits _sa_instance_state."""
        i = self.value()
        d = i.__dict__.copy()
        d.pop('_sa_instance_state', None)
        self.assertEqual(str(i), '[{}] ({}) {}'.format(self.name, i.id, d))

    def test_todict(self):
        """Test to_dict returns consistent dictionary representation."""
        i = self.value()
        n = i.to_dict()
        self.assertEqual(i.to_dict(), n)

    def test_kwargs_none(self):
        """Test None keyword argument key raises TypeError."""
        n = {None: None}
        with self.assertRaises(TypeError):
            self.value(**n)

    def test_kwargs_one(self):
        """Test instantiation with a single custom keyword argument."""
        n = {'Name': 'test'}
        new = self.value(**n)
        self.assertEqual(new.Name, 'test')

    def test_id(self):
        """Test id attribute is a string."""
        new = self.value()
        self.assertEqual(type(new.id), str)

    def test_created_at(self):
        """Test created_at attribute is a datetime."""
        new = self.value()
        self.assertEqual(type(new.created_at), datetime.datetime)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     'FileStorage only')
    def test_updated_at(self):
        """Test updated_at changes on save in FileStorage mode."""
        new = self.value()
        self.assertEqual(type(new.updated_at), datetime.datetime)
        n = new.to_dict()
        new = BaseModel(**n)
        time.sleep(0.01)
        new.save()
        time.sleep(0.01)
        new.save()
        self.assertFalse(new.created_at == new.updated_at)
