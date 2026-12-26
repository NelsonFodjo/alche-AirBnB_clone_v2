# Web Flask

This directory contains the Flask routes and Jinja templates for the AirBnB
clone's web interface.

## Prerequisites

- Python 3
- Flask
- The project's Python dependencies and storage configuration

From the repository root, set up the project path and run a standalone route:

```bash
PYTHONPATH=. python3 web_flask/0-hello_route.py
```

Open `http://localhost:5000/`.

Each numbered Python file starts a separate Flask application. Run only one
application at a time. For example:

```bash
PYTHONPATH=. python3 web_flask/100-hbnb.py
```

Then open `http://localhost:5000/hbnb`.

## Routes

| File | Route | Description |
| --- | --- | --- |
| `0-hello_route.py` | `/` | Returns `Hello HBNB!` |
| `1-hbnb_route.py` | `/hbnb` | Returns `HBNB` |
| `2-c_route.py` | `/c/<text>` | Returns formatted text |
| `3-python_route.py` | `/python/<text>` | Returns Python-prefixed text |
| `4-number_route.py` | `/number/<n>` | Returns text for integer routes |
| `5-number_template.py` | `/number_template/<n>` | Renders a number template |
| `6-number_odd_or_even.py` | `/number_odd_or_even/<n>` | Renders odd/even content |
| `7-states_list.py` | `/states_list` | Lists states from storage |
| `8-cities_by_states.py` | `/cities_by_states` | Lists cities grouped by state |
| `9-states.py` | `/states` and `/states/<id>` | Lists states or one state |
| `10-hbnb_filters.py` | `/hbnb_filters` | Renders states and amenities |
| `100-hbnb.py` | `/hbnb` | Renders the full place listing page |

## Storage

The database-backed routes read from the storage engine selected by the
`HBNB_TYPE_STORAGE` environment variable. To use file storage, leave this
variable unset. To use MySQL-backed storage:

```bash
export HBNB_TYPE_STORAGE=db
export HBNB_MYSQL_USER=hbnb_dev
export HBNB_MYSQL_PWD=hbnb_dev_pwd
export HBNB_MYSQL_HOST=localhost
export HBNB_MYSQL_DB=hbnb_dev_db
```

The database must exist and contain the required schema and data before
starting a database-backed application.

## Structure

- `templates/`: Jinja HTML templates used by the Flask routes.
- `static/`: Images and stylesheets used by the web templates.
