from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from typing import Dict
import uvicorn
import os

from utils import DatabaseOperator, load_json

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
SCHEMA_DATA = load_json(os.path.join(PROJECT_DIR, "config", "schema.json"))

db = DatabaseOperator(os.path.join(PROJECT_DIR, SCHEMA_DATA["database"]["path"]))

db.init_database(SCHEMA_DATA["tables"], force=False)


app = FastAPI()

# Mount the static files directory
app.mount("/static", StaticFiles(directory="public"), name="static")

@app.get("/agents")
def get_agents():
    try:
        categories = db.get_all("Category", order_by="display_order ASC")
        if len(categories) > 0:
            for index, item in enumerate(categories):
                agents = db.get_all("Agent", {"category": item["id"]})
                categories[index]["children"] = agents
        return {"status": "success", "data": categories}
    except Exception as e:
        print(f"Error getting agents: {e}")
        return {"status": "error", "data": []}



@app.get("/agent/{agent_id}")
def get_agent(agent_id: str):
    try:
        agent_info = db.get_one("Agent", {"id": str(agent_id)})
        return {"status": "success", "data": agent_info}
    except Exception as e:
        print(f"Error getting agents: {e}")
        return {"status": "error", "data": []}
    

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


if __name__ == "__main__":
    try:
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        print(f"Error starting server: {e}")
        exit(1)
    finally:
        print("db close...")
        db.close()