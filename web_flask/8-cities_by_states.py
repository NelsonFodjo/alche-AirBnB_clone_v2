#!/usr/bin/python3
"""Flask web application serving /cities_by_states."""
from flask import Flask, render_template
from models import storage
from models.state import State

app = Flask(__name__)


@app.teardown_appcontext
def close_storage(exception):
    """Remove the current storage session after each request."""
    storage.close()


def by_name(cls):
    """Return all objects of a class sorted by name."""
    return sorted(storage.all(cls).values(), key=lambda obj: obj.name)


@app.route("/cities_by_states", strict_slashes=False)
def cities_by_states():
    """Render the states sorted by name."""
    return render_template("8-cities_by_states.html", states=by_name(State))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
