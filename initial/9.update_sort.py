"""
调整分类顺序
加入工作流分类
"""
import uuid
import os
import sys

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import DatabaseOperator, load_json

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))

SCHEMA_DATA = load_json(os.path.join(PROJECT_DIR, "config", "schema.json"))




category_data = [{
    "title": "序列分析",
    "title_en": "Sequence Analysis",
    "display_order": 1,
}, {
    "title": "生信绘图",
    "title_en": "Bioinformatics mapping",
    "display_order": 2,
}, {
    "title": "遗传解析",
    "title_en": "Genetic Analysis",
    "display_order": 3,
}, {
    "title": "全基因组选择",
    "title_en": "Genomic selection",
    "display_order": 4,
}, {
    "title": "工作流",
    "title_en": "Workflow",
    "display_order": 5,
}, {
    "title": "其他",
    "title_en": "Other",
    "display_order": 100,
}]


if __name__ == "__main__":
    try:
        # 添加Category
        for category in category_data:
            category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, category["title"]))
            db.upsert_one(
                "Category", 
                category,
                {
                    "id": category_id
                }
            )
        print("数据更新成功")
    except Exception as e:
        print(f"数据更新失败: {e}")
    finally:
        db.close()
        print("数据库连接已关闭")