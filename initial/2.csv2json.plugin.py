"""
添加插件数据
"""
import os
import sys

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import DatabaseOperator

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))

data = [{
    "title":"CSV2JSON",
    "description":"将CSV文件转换为JSON文件",
    "context":"""
    # 本插件具备将CSV文件转换成JSON文件的功能
    ---
    ## 如何使用：
    1. 在软件中选择CSV文件
    2. 在软件中结果输出路径
    3. 点击执行按钮
    """,
    "version":"V1.0.0",
    "file_name":"csv2json.zip",
}];


if __name__ == "__main__":
    try:
        for item in data:
            db.insert_one("Plugin", item)
        print("数据添加成功")
    except Exception as e:
        print(f"数据添加失败: {e}")
    finally:
        db.close()
        print("数据库连接已关闭")