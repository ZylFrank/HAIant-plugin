from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from typing import Dict
import uvicorn
import os

from utils import DatabaseOperator, load_json

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
SCHEMA_DATA = load_json(os.path.join(PROJECT_DIR, "config", "schema.json"))

db = DatabaseOperator(os.path.join(PROJECT_DIR, SCHEMA_DATA["database"]["path"]));
db.init_database(SCHEMA_DATA["tables"]);

# db.init_database(SCHEMA_DATA["tables"], force=True); # will drop existing tables and create new ones


app = FastAPI()

# Mount the static files directory
app.mount("/static", StaticFiles(directory="public"), name="static")


@app.get("/plugins")
def read_root():
    return {"message": "Welcome to the API"}


@app.get("/plugin/{plugin_id}")
def read_plugin(plugin_id: str) -> Dict:
    """
    Get plugin information by ID
    """
    plugin = db.get_one("Plugin", {"id": plugin_id})
    if not plugin:
        return {"error": "Plugin not found"}
    return plugin


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)