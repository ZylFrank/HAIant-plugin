"""
加入遗传解析插件(gwas, rqtl)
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
        category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "其他"))
        agent_data = [{
            "title":"AutoGP",
            "title_en":"AutoGP",
            "context":"AutoGP集成了高质量SNP筛选、轻便的田间表型采集系统，以及功能完备的GS功能模块，为育种者提供了一体化解决方案。",
            "context_en":"AutoGP has become a high-quality SNP filtering, compact field trial design system, and a comprehensive GS function module, providing a one-body solution for breeders.",
            "description":"AutoGP提供了五个核心功能模块：模型训练、表型预测、集成训练与预测、最优亲本选择，以及集成训练与选择。用户可以从模型库中灵活选择五种机器学习模型（SVM、XGBoost、GBDT、MLP和RF）或四种常用深度学习模型（DeepGS、DLGWAS、DNNGP和SoyDNGP），以确定最适合的GS模型。",
            "description_en":"AutoGP provides five core function modules: model training, trait prediction, integration training and prediction, optimal parent selection, and integration training and selection. Users can choose from five machine learning models (SVM, XGBoost, GBDT, MLP and RF) or four commonly used deep learning models (DeepGS, DLGWAS, DNNGP and SoyDNGP) to determine the best GS model.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "autoGP.zip",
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