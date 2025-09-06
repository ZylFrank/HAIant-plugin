"""
初始化数据库
"""
import uuid
import os
import sys
import csv

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import DatabaseOperator, load_json

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))

SCHEMA_DATA = load_json(os.path.join(PROJECT_DIR, "config", "schema.json"))


category_data = [{
    "title": "智能体应用",
    "title_en": "Agent Application",
    "id": str(uuid.uuid5(uuid.NAMESPACE_URL, "智能体应用"))
}, {
    "title": "序列分析",
    "title_en": "Sequence Analysis",
    "id": str(uuid.uuid5(uuid.NAMESPACE_URL, "序列分析"))
}, {
    "title": "生信绘图",
    "title_en": "Bioinformatics mapping",
    "id": str(uuid.uuid5(uuid.NAMESPACE_URL, "生信绘图"))
}, {
    "title": "其他",
    "title_en": "Other",
    "id": str(uuid.uuid5(uuid.NAMESPACE_URL, "其他"))
}]

def read_csv(fp):
    file_data = []
    with open(fp, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            file_data.append(row)

    return file_data


if __name__ == "__main__":
    try:
        db.init_database(SCHEMA_DATA["tables"], force=True)
        # 初始化Category
        db.insert_many("Category", category_data)
        # 初始化Agent
        agent_data = read_csv("../agent-list-0906.txt")
        # 格式化 agent 数据
        for index, agent in enumerate(agent_data):
            agent_data[index]["id"] = str(uuid.uuid5(uuid.NAMESPACE_URL, agent["title"]))
            agent_data[index]["category"] = str(uuid.uuid5(uuid.NAMESPACE_URL, agent["category"]))

        db.insert_many("Agent", agent_data)
        print("数据添加成功")
    except Exception as e:
        print(f"数据添加失败: {e}")
    finally:
        db.close()
        print("数据库连接已关闭")