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
    "title": "全基因组选择",
    "title_en": "Genomic selection",
    "id": str(uuid.uuid5(uuid.NAMESPACE_URL, "全基因组选择"))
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
        # 添加Category
        db.insert_many("Category", category_data)
        # 初始化Agent
        agent_data = read_csv("../plugins-gs-260307.txt")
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