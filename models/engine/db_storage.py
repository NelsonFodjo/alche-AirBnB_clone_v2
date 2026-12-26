#!/usr/bin/python3
"""Defines the DBStorage engine using SQLAlchemy and MySQLdb."""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from models.base_model import Base
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class DBStorage:
    """Manages persistence of model instances in a MySQL database."""

    __engine = None
    __session = None
    CLASSES = {
        "User": User,
        "State": State,
        "City": City,
        "Amenity": Amenity,
        "Place": Place,
        "Review": Review,
    }

    def __init__(self):
        """Initialize SQLAlchemy engine and drop tables in test env."""
        user = os.environ.get("HBNB_MYSQL_USER")
        pwd = os.environ.get("HBNB_MYSQL_PWD")
        host = os.environ.get("HBNB_MYSQL_HOST", "localhost")
        db = os.environ.get("HBNB_MYSQL_DB")
        env = os.environ.get("HBNB_ENV")

        url = "mysql+mysqldb://{}:{}@{}/{}".format(user, pwd, host, db)
        self.__engine = create_engine(url, pool_pre_ping=True)

        if env == "test":
            Base.metadata.drop_all(self.__engine)

    def all(self, cls=None):
        """Query objects from current DB session and return dict by key."""
        result = {}
        if cls is None:
            target_classes = list(self.CLASSES.values())
        else:
            if isinstance(cls, str):
                target_cls = self.CLASSES.get(cls)
            else:
                target_cls = cls
            target_classes = [target_cls] if target_cls is not None else []

        for model_cls in target_classes:
            objs = self.__session.query(model_cls).all()
            for obj in objs:
                key = "{}.{}".format(obj.__class__.__name__, obj.id)
                result[key] = obj
        return result

    def new(self, obj):
        """Add obj to the current database session."""
        if obj is not None:
            self.__session.add(obj)

    def save(self):
        """Commit all changes of the current database session."""
        self.__session.commit()

    def delete(self, obj=None):
        """Delete obj from the current database session if not None."""
        if obj is not None:
            self.__session.delete(obj)

    def reload(self):
        """Create tables, session factory, and thread-safe scoped session."""
        Base.metadata.create_all(self.__engine)
        session_factory = sessionmaker(
            bind=self.__engine, expire_on_commit=False
        )
        self.__session = scoped_session(session_factory)

    def close(self):
        """Close/remove the current session."""
        if self.__session is not None:
            self.__session.remove()
