"""
测试
"""
import os
import sys

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import DatabaseOperator

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))


# data = db.get_one("Plugin", {"id": "1"})

data = db.get_all("Plugin")

print(data)