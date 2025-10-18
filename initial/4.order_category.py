"""
给分类排序
"""
import uuid
import os
import sys
import csv

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import DatabaseOperator

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))


def read_csv(fp):
    file_data = []
    with open(fp, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            file_data.append(row)

    return file_data


if __name__ == "__main__":
    try:
        # 给分类添加order
        categories = [
            "智能体应用",
            "序列分析",
            "生信绘图",
            "遗传解析",
            "其他",
        ]
        for index, category in enumerate(categories):
            category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, category))
            db.update_one(
                "Category", 
                {
                    "display_order": index,
                },
                {
                    "id": category_id
                }
            )
        
        print("Category 顺序更改成功")
    except Exception as e:
        print(f"失败: {e}")
    finally:
        db.close()
        print("数据库连接已关闭")