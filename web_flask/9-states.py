#!/usr/bin/python3
"""Flask web application listing states and their cities."""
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


@app.route("/states", strict_slashes=False)
def states():
    """Render all states sorted by name."""
    return render_template("9-states.html", states=by_name(State))


@app.route("/states/<id>", strict_slashes=False)
def state_by_id(id):
    """Render one state and its cities, or a not found message."""
    state = storage.all(State).get("State.{}".format(id))
    return render_template("9-states.html", states=None, state=state)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
