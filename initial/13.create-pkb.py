"""
调整分类顺序
加入工作流分类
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
        db.insert_one("Category", {
            "title": "知识库资源",
            "title_en": "Knowledge Base Resource",
            "id": category_id,
            "display_order": 6
        })

        agent_data = [{
            "title":"玉米英文文献",
            "title_en":"English Literature on Maize",
            "description": "从PubMed上收集了2020-2026年与玉米相关的文献资源信息。",
            "description_en": "Literature resources related to corn were collected from PubMed between 2020 and 2026.",
            "context": "从PubMed上收集了2020-2026年与玉米相关的文献资源信息（包括作者、题目、摘要和引用信息等）共计36860篇。",
            "context_en": "A total of 36,860 literature resources related to corn (including authors, titles, abstracts, and citation information) were collected from PubMed between 2020 and 2026.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "pubmed_maize_english_literature_2020_2026.zip",
        }, {
            "title":"玉米中文文献",
            "title_en":"Chinese Literature on Maize",
            "description": "从国内核心期刊上收集的玉米相关文献资源信息。",
            "description_en": "Literature resources related to corn collected from domestic core journals.",
            "context": "从国内核心期刊上（作物学报、中国农业科学、玉米科学等）收集的玉米相关文献资源信息，共计7433篇。",
            "context_en": "A total of 7,433 maize-related literature resources were collected from domestic core journals (including Acta Agrarum Sinicorum, China Agricultural Science, Maize Science, etc.).",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "maize_chinese_literature.zip",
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