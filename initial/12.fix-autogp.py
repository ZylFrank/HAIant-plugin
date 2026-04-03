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
        # 加入 AutoGP-PS、AutoGP-GS
        category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "全基因组选择"))
        agent_data = [{
            "title":"AutoGP-亲本选择",
            "title_en":"AutoGP Parent Selection",
            "description": "基于深度学习的基因组选择与亲本优选分析平台，支持DLGWAS和DeepGS模型",
            "description_en": "A deep learning-based genomic selection and parent optimization platform supporting DLGWAS and DeepGS models",
            "context": "AutoGP是一个基因组选择（Genomic Selection, GS）亲本优选工具，支持DLGWAS和DeepGS两种深度学习模型。用户需提供训练基因型文件、表型文件用于模型训练；再提供候选亲本群体基因型文件与目标亲本基因序列文件，平台将模拟所有杂交组合并预测育种值，最终筛选出最优候选亲本。",
            "context_en": "AutoGP is a genomic selection parent optimization tool supporting DLGWAS and DeepGS models. Users provide training genotype and phenotype files for model training, then provide a candidate parent genotype file and a target parent sequence file. The platform simulates all cross combinations, predicts breeding values, and outputs the optimal candidate parents.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "AutoGP-GS.zip",
        }, {
            "title":"AutoGP-基因组选择",
            "title_en":"AutoGP Genomic Selection",
            "description": "基于深度学习的基因组选择预测分析平台",
            "description_en": "A deep learning-based genomic selection prediction platform",
            "context": "AutoGP是一个基因组选择（Genomic Selection, GS）分析工具。用户需提供训练用基因型文件（VCF格式）、表型文件（CSV格式）以及预测用基因型文件，平台将自动完成模型训练并输出预测结果。",
            "context_en": "AutoGP is a genomic selection (GS) analysis tool. Users provide a training genotype file (VCF format), a phenotype file (CSV format), and a prediction genotype file. The platform will automatically train the model and output prediction results.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "AutoGP-GS.zip",
        }, {
            "title":"AutoGP-客户端",
            "title_en":"AutoGP-Client",
            "context":"AutoGP集成了高质量SNP筛选、轻便的田间表型采集系统，以及功能完备的GS功能模块，为育种者提供了一体化解决方案。",
            "context_en":"AutoGP has become a high-quality SNP filtering, compact field trial design system, and a comprehensive GS function module, providing a one-body solution for breeders.",
            "description":"AutoGP提供了五个核心功能模块：模型训练、表型预测、集成训练与预测、最优亲本选择，以及集成训练与选择。用户可以从模型库中灵活选择五种机器学习模型（SVM、XGBoost、GBDT、MLP和RF）或四种常用深度学习模型（DeepGS、DLGWAS、DNNGP和SoyDNGP），以确定最适合的GS模型。",
            "description_en":"AutoGP provides five core function modules: model training, trait prediction, integration training and prediction, optimal parent selection, and integration training and selection. Users can choose from five machine learning models (SVM, XGBoost, GBDT, MLP and RF) or four commonly used deep learning models (DeepGS, DLGWAS, DNNGP and SoyDNGP) to determine the best GS model.",
            "category": str(uuid.uuid5(uuid.NAMESPACE_URL, "其他")),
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

        # 删除原来的autoGP
        row_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "AutoGP"))
        db.delete_one("Agent", row_id)
        print("删除原有的AutoGP")

    except Exception as e:
        print(f"数据添加失败: {e}")
    finally:
        db.close()
        print("数据库连接已关闭")