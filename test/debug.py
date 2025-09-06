"""
测试
"""
import os
import sys

# Add parent directory to sys.path
# sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# from utils import DatabaseOperator

# PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))


# # data = db.get_one("Plugin", {"id": "1"})

# data = db.get_all("Plugin")

# print(data)


import uuid

print(uuid.uuid5(uuid.NAMESPACE_URL, "智能体应用"))
print(uuid.uuid4())

import csv

file_data = []
with open("C:\\Users\\Yunlong\\Downloads\\agent-list.txt", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter="\t")
    for row in reader:
        file_data.append(row)

print(file_data)
