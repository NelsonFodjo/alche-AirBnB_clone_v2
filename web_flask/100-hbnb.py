#!/usr/bin/python3
"""Flask web application serving the full HBNB page."""
from flask import Flask, render_template
from models import storage
from models.amenity import Amenity
from models.place import Place
from models.state import State
from models.user import User

app = Flask(__name__)


@app.teardown_appcontext
def close_storage(exception):
    """Remove the current storage session after each request."""
    storage.close()


def by_name(cls):
    """Return all objects of a class sorted by name."""
    return sorted(storage.all(cls).values(), key=lambda obj: obj.name)


@app.route("/hbnb", strict_slashes=False)
def hbnb():
    """Render the page with filters and places."""
    users = {user.id: user for user in storage.all(User).values()}
    return render_template("100-hbnb.html", states=by_name(State),
                           amenities=by_name(Amenity),
                           places=by_name(Place), users=users)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
