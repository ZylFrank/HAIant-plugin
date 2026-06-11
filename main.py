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

# 默认开启swagger
# app = FastAPI()

# 关闭swagger
app = FastAPI(docs_url=None, redoc_url=None)


# Mount the static files directory
app.mount("/static", StaticFiles(directory="public"), name="static")


@app.get("/agent/query")
def query_agents(keywords: str = ""):
    """
    接受一个包括多个关键词的参数
    根据关键词模糊查询数据库Agent表的description字段，
    最终返回匹配到的结果

    Args:
        keywords: 逗号分隔的关键词字符串，例如 "RNA,测序,分析"

    Returns:
        包含匹配结果的JSON响应
    """
    try:
        if not keywords:
            return {"status": "success", "data": []}

        # 分割关键词，去除空白字符
        keyword_list = [k.strip() for k in keywords.split(",") if k.strip()]
        if not keyword_list:
            return {"status": "success", "data": []}

        # 构建SQL查询：在description和description_en字段中搜索，并关联Category表
        conditions = []
        params = []

        for keyword in keyword_list:
            # 在description字段中模糊匹配
            conditions.append("(Agent.description LIKE ? OR Agent.description_en LIKE ?)")
            # 使用%keyword%进行模糊匹配
            params.append(f"%{keyword}%")
            params.append(f"%{keyword}%")

        # 使用OR连接多个关键词的条件（满足任意关键词）
        where_clause = " OR ".join(conditions)
        sql = f"""
        SELECT
            Agent.*,
            Category.title AS category_title,
            Category.title_en AS category_title_en,
            Category.display_order AS category_display_order
        FROM Agent
        LEFT JOIN Category ON Agent.category = Category.id
        WHERE {where_clause}
        """

        # 执行查询
        db.cursor.execute(sql, tuple(params))
        results = db.cursor.fetchall()

        return {"status": "success", "data": results}

    except Exception as e:
        print(f"Error querying agents: {e}")
        return {"status": "error", "data": []}


@app.get("/agents")
def get_agents():
    try:
        categories = db.get_all("Category", order_by="display_order ASC")
        if len(categories) > 0:
            for index, item in enumerate(categories):
                # 使用原生SQL查询，关联Category表获取完整的category信息
                sql = """
                SELECT
                    Agent.*,
                    Category.title AS category_title,
                    Category.title_en AS category_title_en,
                    Category.display_order AS category_display_order
                FROM Agent
                LEFT JOIN Category ON Agent.category = Category.id
                WHERE Agent.category = ?
                """
                db.cursor.execute(sql, (item["id"],))
                agents = db.cursor.fetchall()
                categories[index]["children"] = agents
        return {"status": "success", "data": categories}
    except Exception as e:
        print(f"Error getting agents: {e}")
        return {"status": "error", "data": []}



@app.get("/agent/{agent_id}")
def get_agent(agent_id: str):
    try:
        # 使用原生SQL查询，关联Category表获取完整的category信息
        sql = """
        SELECT
            Agent.*,
            Category.title AS category_title,
            Category.title_en AS category_title_en,
            Category.display_order AS category_display_order
        FROM Agent
        LEFT JOIN Category ON Agent.category = Category.id
        WHERE Agent.id = ?
        """
        db.cursor.execute(sql, (str(agent_id),))
        agent_info = db.cursor.fetchone()

        if not agent_info:
            return {"status": "error", "data": [], "message": "Agent not found"}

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