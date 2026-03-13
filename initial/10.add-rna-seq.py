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
        category_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "工作流"))
        agent_data = [{
            "title":"RNA-seq",
            "title_en":"RNA-seq",
            "context":"- 模块一：质量控制 (QC)\n\n质量控制是RNA-seq数据分析的第一步，其目的是评估和改善原始测序数据的质量，为后续分析步骤提供高质量的数据基础。\n\n- 模块二：序列比对 (Align)\n\n序列比对是RNA-seq数据分析的关键步骤，其目的是将测序得到的reads映射到参考基因组上，从而确定每个read在基因组中的位置。\n\n- 模块三：基因表达定量 (Count)\n\n基因表达定量是RNA-seq分析的核心步骤之一，其目的是统计每个基因的reads数量，反映基因的表达丰度，为后续的差异表达分析提供数据基础。\n\n- 模块四：差异表达可视化 (Vis)\n\n差异表达可视化工具能够基于基因表达矩阵自动生成火山图和热图，帮助研究人员直观地识别和分析差异表达基因。",
            "context_en":"- Module 1: Quality Control (QC)\n\nQuality control is the first step in RNA-seq data analysis. Its purpose is to evaluate and improve the quality of raw sequencing data, providing a high-quality data foundation for subsequent analysis steps.\n\n- Module 2: Sequence Alignment (Align)\n\nSequence alignment is a key step in RNA-seq data analysis. Its purpose is to map sequencing reads to the reference genome, thereby determining the position of each read in the genome.\n\n- Module 3: Gene Expression Quantification (Count)\n\nGene expression quantification is one of the core steps in RNA-seq analysis. Its purpose is to count the number of reads for each gene, reflecting gene expression abundance and providing a data foundation for subsequent differential expression analysis.\n\n- Module 4: Differential Expression Visualization (Vis)\n\nThe differential expression visualization tool can automatically generate volcano plots and heatmaps based on the gene expression matrix, helping researchers visually identify and analyze differentially expressed genes.",
            "description":"本项目提供了一套完整的RNA-seq（转录组测序）数据分析流程，包含四个核心分析模块：质量控制（QC）、序列比对（Align）、基因表达定量（Count）和差异表达可视化（Vis）。整个流程采用Python-R混合架构，通过模块化设计实现了从原始测序数据到差异表达结果的全自动化分析。",
            "description_en":"This project provides a complete RNA-seq (transcriptome sequencing) data analysis pipeline, consisting of four core analysis modules: quality control (QC), sequence alignment (Align), gene expression quantification (Count), and differential expression visualization (Vis). The entire process adopts a Python-R hybrid architecture, achieving full automation from raw sequencing data to differential expression results through modular design.",
            "category": category_id,
            "version": "V1.0.0",
            "file_name": "RNA-seq.zip",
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