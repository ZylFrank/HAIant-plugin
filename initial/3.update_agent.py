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
        category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "遗传解析"))
        db.upsert_one(
            "Category", 
            {
                "title": "遗传解析",
                "title_en": "Genetic Analysis",
                "id": category_id
            },
            {
                "id": category_id
            }
        )
        agent_data = [{
            "title":"R/qtl",
            "title_en":"R/qtl",
            "context":"鉴定和定位控制数量性状（复杂性状）的基因组区域。",
            "context_en":"Identifying and locating genomic regions that control quantitative traits (complex traits). ",
            "description":"根据基因型和表型数据，使用R/qtl包鉴定和定位控制数量性状（复杂性状）的基因组区域。",
            "description_en":"Genome regions controlling quantitative traits (complex traits) were identified and localized using the R/qtl package based on genotype and phenotypic data.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "rqtl.zip",
        }, {
            "title":"关联分析",
            "title_en":"Association analysis",
            "context":"在基因组范围内，系统地寻找与特定表型（性状）显著相关的遗传变异。",
            "context_en":"At the genome level, systematically search for genetic variation that is significantly associated with a particular phenotype (trait).",
            "description":"本插件使用plink软件对基因型和表型数据进行质量控制和PCA分析，并将PCA结果作为协变量进行关联分析。",
            "description_en":"This plugin utilizes plink software for quality control and PCA analysis of genotype and phenotype data, with PCA results serving as covariates in the association analysis. ",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "plink_gwas.zip",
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