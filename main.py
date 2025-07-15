from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from typing import Dict
import uvicorn
import os
from params_type import CreatePluginRequest, DeletePluginRequest

from utils import DatabaseOperator, load_json

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
SCHEMA_DATA = load_json(os.path.join(PROJECT_DIR, "config", "schema.json"))

db = DatabaseOperator(os.path.join(PROJECT_DIR, SCHEMA_DATA["database"]["path"]));
# db.init_database(SCHEMA_DATA["tables"]);

db.init_database(SCHEMA_DATA["tables"], force=False);


app = FastAPI()

# Mount the static files directory
app.mount("/static", StaticFiles(directory="public"), name="static")


@app.get("/plugins")
def get_plugins():
    plugins = db.get_all("Plugin");
    if not plugins:
        return []
    return plugins


@app.get("/plugin/{plugin_id}")
def read_plugin(plugin_id: str) -> Dict:
    """
    Get plugin information by ID
    """
    plugin = db.get_one("Plugin", {"id": str(plugin_id)})
    if not plugin:
        return {"error": "Plugin not found"}
    return plugin


@app.post("/plugin")
def create_plugin(data: CreatePluginRequest):
    """
    创建插件
    """
    try:
        plugin_data = {
            "title": data.title,
            "description": data.description,
            "context": data.context,
            "version": data.version,
            "file_name": data.file_name
        }

        if data.secret == "vCZmZPQ8xecZRQTyMT7c":
            plugin = db.insert_one("Plugin", plugin_data)
            return plugin
        else:
            return {"message": "Invalid secret key", "details": "The provided secret is incorrect."}

    except Exception as e:
        print("=error=>", e)
        return {"message": "error", "details": str(e)}


@app.delete("/plugin")
def delete_plugin(data:DeletePluginRequest):
    """
    删除插件
    """
    try:
        if data.secret == "vCZmZPQ8xecZRQTyMT7c":
            plugin = db.delete_one("Plugin", int(data.id))
            return plugin
        else:
            return {"message": "Invalid secret key", "details": "The provided secret is incorrect."}
    except Exception as e:
        print("=error=>", e)
        return {"message": "error", "details": str(e)}


if __name__ == "__main__":
    try:
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        print(f"Error starting server: {e}")
        exit(1)
    finally:
        print("db close...")
        db.close()