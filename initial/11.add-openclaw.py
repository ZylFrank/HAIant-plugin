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

if __name__ == "__main__":
    try:
        category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "其他"))
        agent_data = [{
            "title":"OpenClaw",
            "title_en":"OpenClaw",
            "context":"清理收件箱、发送邮件、管理日程、查询航班信息。 通过WhatsApp、Telegram或您常用的任何聊天应用即可完成。",
            "context_en":"Clears your inbox, sends emails, manages your calendar, checks you in for flights. All from WhatsApp, Telegram, or any chat app you already use.",
            "description":"真正能够执行任务的人工智能。",
            "description_en":"The AI that actually does things.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "openclaw.zip",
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