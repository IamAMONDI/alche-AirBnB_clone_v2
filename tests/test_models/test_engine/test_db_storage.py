#!/usr/bin/python3
"""Unit tests for the DBStorage engine and its documentation."""
import os
import unittest
from models import storage
from models.engine import db_storage
from models.engine.db_storage import DBStorage
from models.state import State


class TestDBStorageDocs(unittest.TestCase):
    """Tests module, class, and method docstrings for DBStorage."""

    def test_module_and_class_docstrings(self):
        """Verify db_storage module and DBStorage class have docstrings."""
        self.assertIsNotNone(db_storage.__doc__)
        self.assertTrue(len(db_storage.__doc__.strip()) > 0)
        self.assertIsNotNone(DBStorage.__doc__)
        self.assertTrue(len(DBStorage.__doc__.strip()) > 0)

    def test_method_docstrings(self):
        """Verify all DBStorage methods have docstrings."""
        methods = (
            '__init__',
            'all',
            'new',
            'save',
            'delete',
            'reload',
            'close',
        )
        for name in methods:
            method = getattr(DBStorage, name)
            self.assertIsNotNone(method.__doc__)
            self.assertTrue(len(method.__doc__.strip()) > 0)


@unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') != 'db', 'DBStorage only')
class TestDBStorage(unittest.TestCase):
    """Tests DBStorage CRUD operations against MySQL."""

    def test_all_returns_dict(self):
        """Verify storage.all() returns a dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_new_save_all_delete_close(self):
        """Verify new, save, all, delete, and close work for State."""
        state = State(name="TestStateDB")
        key = "State.{}".format(state.id)
        try:
            storage.new(state)
            storage.save()
            self.assertIn(key, storage.all(State))
            storage.delete(state)
            storage.save()
            self.assertNotIn(key, storage.all(State))
            storage.close()
        finally:
            if key in storage.all(State):
                storage.delete(storage.all(State)[key])
                storage.save()


if __name__ == "__main__":
    unittest.main()
