"""
添加玉米基因信息
"""
import uuid
import os
import sys

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import DatabaseOperator

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))

if __name__ == "__main__":
    try:
        # 创建知识库资源包插件分类
        category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "知识库资源"))
        agent_data = [{
            "title":"玉米基因信息",
            "title_en":"Maize Gene Information",
            "description": "从MaizeGDB收集的基因信息。",
            "description_en": "Gene information collected from MaizeGDB.",
            "context": "根据玉米的基因ID从MaizeGDB收集的基因信息，共计44303个。",
            "context_en": "Based on the gene IDs of maize, a total of 44,303 genetic entries were collected from MaizeGDB.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "maizegdb_gene_reports.zip",
        }]
        for index, agent in enumerate(agent_data):
            row_data = {
                **agent,
                "id": str(uuid.uuid5(uuid.NAMESPACE_URL, agent["title"])),
            }
            db.upsert_one("Agent", row_data, {"id": row_data["id"]})

        print("数据添加成功")

    except Exception as e:
        print(f"数据添加失败: {e}")
    finally:
        db.close()
        print("数据库连接已关闭")