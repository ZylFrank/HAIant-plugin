# App Plugins Service

This repository provides a lightweight FastAPI service for serving plugin and agent metadata from a local SQLite database.

It is mainly used as a small catalog backend:

- `Agent` records are grouped by category
- `Plugin` records can be queried individually or as a list
- static files are exposed from the `public/` directory

## Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- SQLite

## Project Structure

```text
app-plugins/
|-- config/
|   `-- schema.json
|-- initial/
|   `-- *.py
|-- public/
|-- test/
|-- utils/
|   |-- db_operator.py
|   `-- load_json.py
|-- app_plugins.db
|-- main.py
|-- requirements.txt
`-- Dockerfile
```

## What the Service Exposes

The API currently includes:

- `GET /agents` to return all categories with nested agent items
- `GET /agent/{agent_id}` to return one agent by ID
- `GET /agent/query?keywords=...` to search agents by comma-separated keywords
- `GET /plugins` to return all plugin records
- `GET /plugin/{plugin_id}` to return one plugin by ID

Swagger and ReDoc are disabled in `main.py`, so the service does not expose built-in API docs by default.

## Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the API server

```bash
python main.py
```

The server starts on:

```text
http://127.0.0.1:8000
```

## Example Requests

```bash
curl "http://127.0.0.1:8000/agents"
curl "http://127.0.0.1:8000/agent/query?keywords=RNA,analysis"
curl "http://127.0.0.1:8000/agent/<agent_id>"
curl "http://127.0.0.1:8000/plugins"
curl "http://127.0.0.1:8000/plugin/1"
```

## Database Behavior

At startup, the application loads the schema from `config/schema.json` and initializes the tables defined there if they do not already exist.

The schema file currently defines:

- `Agent`
- `Category`

Important note:

- The API also uses a `Plugin` table.
- `Plugin` is not defined in `config/schema.json`.
- That means `/plugins` and `/plugin/{plugin_id}` depend on an existing `Plugin` table already being present in `app_plugins.db`.

## Data Initialization

The `initial/` directory contains one-off database bootstrap and update scripts.

The most important script is:

```bash
python initial/1.initial_db.py
```

This script:

- recreates the schema-managed tables with `force=True`
- inserts initial category data
- imports agent data from a tab-separated source file

Additional scripts in `initial/` add or update specific agent groups and category ordering. These scripts are maintenance utilities rather than a formal migration system, and some of them depend on local data files that may not be included in every checkout.

## Static Files

The application mounts the `public/` directory at:

```text
/static
```

## Docker

Build the image:

```bash
docker build -t app-plugins:latest .
```

Run the container:

```bash
docker run --rm -p 8000:8000 app-plugins:latest
```

Notes:

- The current `Dockerfile` expects a pre-existing virtual environment inside the image runtime command.
- If you plan to use Docker in production, you will likely want to simplify the image startup command and install dependencies during build.

## Development Notes

- The database file is `app_plugins.db`
- The service uses `uvicorn.run(app, host="0.0.0.0", port=8000)`
- Search is performed with SQL `LIKE` against `Agent.description` and `Agent.description_en`
- Categories are returned in `display_order ASC`

## License

This project is licensed under the MIT License. See `LICENSE` for details.
