"""
加入遗传解析插件(deepBSA)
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
        # 创建分类
        category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "遗传解析"))

        agent_data = [{
            "title":"DeepBSA",
            "title_en":"DeepBSA",
            "context":"DeepBSA中开发了两个全新的算法，分别称为深度学习（DL）和k值（K），可以应用于至少2个被混合的群体。DeepBSA还集成了五种广泛使用的算法，在文章的模拟实验中，DL的绝对偏差和信噪比都优于其他方法。最新更新的DeepBSA提供了Windows和Linux两个版本，下载链接为：http://zeasystemsbio.hzau.edu.cn/Tools。",
            "context_en":"DeepBSA has developed two innovative algorithms—Deep Learning (DL) and K-value—capable of analyzing at least two mixed populations. The software also incorporates five widely-used algorithms, with DL demonstrating superior absolute bias and signal-to-noise ratio in the article's simulation experiments. The latest DeepBSA version is available for both Windows and Linux, accessible at: http://zeasystemsbio.hzau.edu.cn/Tools. ",
            "description":"DeepBSA是一种用于解析复杂性状的创新Bulked Segregant Analysis（BSA）软件",
            "description_en":"DeepBSA is an innovative Bulked Segregant Analysis (BSA) software designed for analyzing complex traits.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "DeepBSA_windows_v1.6.zip",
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