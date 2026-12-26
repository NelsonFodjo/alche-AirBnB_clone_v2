#!/usr/bin/python3
"""Unit tests for HBNBCommand console including parameterized create."""
import os
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage


class TestConsoleParameterizedCreate(unittest.TestCase):
    """Test parameterized create in HBNBCommand."""

    def tearDown(self):
        """Remove file.json if created during FileStorage tests."""
        if (
            os.environ.get("HBNB_TYPE_STORAGE") != "db"
            and os.path.exists("file.json")
        ):
            os.remove("file.json")

    def _run(self, line):
        """Run a single console command and capture stdout."""
        with patch("sys.stdout", new=StringIO()) as buf:
            HBNBCommand().onecmd(line)
            return buf.getvalue().strip()

    @unittest.skipIf(
        os.environ.get("HBNB_TYPE_STORAGE") == "db",
        "Parameterized create tested here for FileStorage",
    )
    def test_create_with_params(self):
        """Test creating Place with string, int, float, and escaped quote."""
        cmd = (
            'create Place city_id="0001" user_id="0001" '
            'name="My_little_\\"cozy\\"_house" number_rooms=4 '
            'number_bathrooms=2 max_guest=10 price_by_night=300 '
            'latitude=37.773972 longitude=-122.431297'
        )
        obj_id = self._run(cmd)
        self.assertTrue(len(obj_id) > 0)
        place = storage.all().get("Place.{}".format(obj_id))
        self.assertIsNotNone(place)
        self.assertEqual(place.name, 'My little "cozy" house')
        self.assertEqual(place.number_rooms, 4)
        self.assertEqual(place.latitude, 37.773972)
        self.assertEqual(place.longitude, -122.431297)


@unittest.skipIf(
    os.environ.get("HBNB_TYPE_STORAGE") != "db",
    "Checks the MySQL tables, DBStorage only",
)
class TestConsoleDatabase(unittest.TestCase):
    """Test that console commands change the database."""

    @staticmethod
    def _count_states():
        """Count the rows of the states table without SQLAlchemy."""
        import MySQLdb

        db = MySQLdb.connect(
            host=os.environ.get("HBNB_MYSQL_HOST", "localhost"),
            user=os.environ.get("HBNB_MYSQL_USER"),
            passwd=os.environ.get("HBNB_MYSQL_PWD"),
            db=os.environ.get("HBNB_MYSQL_DB"),
        )
        cursor = db.cursor()
        cursor.execute("SELECT COUNT(*) FROM states")
        count = cursor.fetchone()[0]
        cursor.close()
        db.close()
        return count

    def test_create_state(self):
        """Creating a State adds exactly one record."""
        before = self._count_states()
        with patch("sys.stdout", new=StringIO()):
            HBNBCommand().onecmd('create State name="California"')
        self.assertEqual(self._count_states(), before + 1)


if __name__ == "__main__":
    unittest.main()
