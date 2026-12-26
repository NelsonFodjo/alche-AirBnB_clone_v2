#!/usr/bin/python3
"""Flask web application serving the HBNB filters page."""
from flask import Flask, render_template
from models import storage
from models.amenity import Amenity
from models.state import State

app = Flask(__name__)


@app.teardown_appcontext
def close_storage(exception):
    """Remove the current storage session after each request."""
    storage.close()


def by_name(cls):
    """Return all objects of a class sorted by name."""
    return sorted(storage.all(cls).values(), key=lambda obj: obj.name)


@app.route("/hbnb_filters", strict_slashes=False)
def hbnb_filters():
    """Render the filters page with states, cities and amenities."""
    return render_template("10-hbnb_filters.html", states=by_name(State),
                           amenities=by_name(Amenity))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
