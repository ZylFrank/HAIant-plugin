"""
添加玉米基因信息
"""
import uuid
import os
import sys

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import DatabaseOperator

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db = DatabaseOperator(os.path.join(PROJECT_DIR, "app_plugins.db"))

if __name__ == "__main__":
    try:
        # 创建知识库资源包插件分类
        other_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "其他"))
        gs_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "全基因组选择"))
        agent_data = [{
            "title":"PubMed文献检索",
            "title_en":"PubMed Literature Search",
            "description": "根据提供的关键词在PubMed上检索相关文献。",
            "description_en": "Search relevant literature on PubMed based on the provided keywords.",
            "context": "基于核心关键词，在PubMed数据库中开展针对性文献检索。采用主题词与自由词结合的策略检索结果，旨在识别并归纳该领域的高质量证据。",
            "context_en": "Based on the identified core keywords, targeted literature searches were conducted in the PubMed database. A search strategy combining controlled vocabulary (MeSH terms) and free-text keywords was employed to retrieve relevant publications, with the aim of identifying and synthesizing high-quality evidence in the field.",
            "category": other_id,
            "version": "V1.0.0",
            "file_name": "pubMed.zip",
        }, {
            "title":"视频表型提取",
            "title_en":"Video2Pheno",
            "description": "根据环绕植株拍摄的视频文件，从中抽离出表型结果。",
            "description_en": "Phenotypic results are extracted from video files captured around the plant.",
            "context": "基于环绕植株拍摄的连续视频序列，采用高斯椭球模型对植株三维结构进行参数化建模。通过该模型对视频帧中的植株表观特征进行拟合与重建，进而从模型中抽离出关键的植株表型参数（如株高、冠层体积、叶面积指数等），实现对植株形态结构的非接触式、高精度量化分析。",
            "context_en": "Based on the continuous video sequence shot around the plant, the Gaussian ellipsoid model is used to perform parametric modeling of the three-dimensional structure of the plant. The model is used to fit and reconstruct the apparent characteristics of plants in video frames, and then extract key plant phenotypic parameters (such as plant height, canopy volume, leaf area index, etc.) from the model to achieve non-contact, high-precision quantitative analysis of plant morphological structures.",
            "category": other_id,
            "version": "V1.0.0",
            "file_name": "Video2Pheno.zip",
        }, {
            "title":"MultiGS-BayesA",
            "title_en":"MultiGS-BayesA",
            "description": "基于 BayesA 方法的基因组选择预测工具",
            "description_en": "Genomic selection prediction tool based on BayesA method",
            "context": "采用 BayesA 贝叶斯回归模型进行基因组预测，假设所有 SNP 效应服从共同的 t 分布，通过马尔可夫链蒙特卡洛（MCMC）方法估计标记效应值，输出基因组育种值、预测准确性、SNP 效应估计及后验分布统计量。",
            "context_en": "Performs genomic prediction using BayesA Bayesian regression model that assumes all SNP effects follow a common t-distribution, estimates marker effects via Markov Chain Monte Carlo (MCMC) methods, outputs genomic breeding values, prediction accuracy, SNP effect estimates, and posterior distribution statistics.",
            "category": gs_id,
            "version": "V1.0.0",
            "file_name": "MultiGS-BayesA.zip",
        }, {
            "title":"MultiGS-BayesB",
            "title_en":"MultiGS-BayesB",
            "description": "基于 BayesB 方法的 SNP 效应估计与基因组预测工具",
            "description_en": "SNP effect estimation and genomic prediction tool based on BayesB method",
            "context": "采用 BayesB 贝叶斯变量选择模型进行基因组分析，自动识别显著 SNP 标记并估计其效应值，适用于稀疏标记效应场景，输出 SNP 效应估计、基因组预测值、交叉验证评估结果及重要位点可视化。",
            "context_en": "Performs genomic analysis using BayesB Bayesian variable selection model to automatically identify significant SNP markers and estimate their effects, suitable for sparse marker effect scenarios, outputs SNP effect estimates, genomic predictions, cross-validation evaluation results, and important marker visualization.",
            "category": gs_id,
            "version": "V1.0.0",
            "file_name": "MultiGS-BayesB.zip",
        }, {
            "title":"MultiGS-BayesC",
            "title_en":"MultiGS-BayesC",
            "description": "基于 BayesC 方法的基因组选择预测工具。",
            "description_en": "Genomic selection prediction tool based on BayesC method.",
            "context": "采用 BayesC 贝叶斯收缩模型进行基因组预测，通过共同的 SNP 包含概率实现效应收缩，平衡模型复杂度与预测精度，输出基因组育种值、预测准确性评估、SNP 效应后验分布及模型收敛诊断。",
            "context_en": "Performs genomic prediction using BayesC Bayesian shrinkage model with common SNP inclusion probability to balance model complexity and prediction accuracy, outputs genomic breeding values, prediction accuracy evaluation, SNP effect posterior distributions, and model convergence diagnostics.",
            "category": gs_id,
            "version": "V1.0.0",
            "file_name": "MultiGS-BayesC.zip",
        }, {
            "title":"MultiGS-LightGBM",
            "title_en":"MultiGS-LightGBM",
            "description": "基于 LightGBM 的高效基因组预测工具",
            "description_en": "Efficient genomic prediction tool based on LightGBM",
            "context": "采用 LightGBM 轻量级梯度提升机进行大规模基因组预测，基于直方优化和 Leaf-wise 生长策略实现高效训练，支持高维 SNP 数据处理，输出基因组预测值、模型评估指标、SNP 重要性分析及训练过程可视化。",
            "context_en": "Performs large-scale genomic prediction using LightGBM (Light Gradient Boosting Machine) with histogram-based optimization and leaf-wise growth strategy for efficient training, supports high-dimensional SNP data processing, outputs genomic predictions, model evaluation metrics, SNP importance analysis, and training process visualization.",
            "category": gs_id,
            "version": "V1.0.0",
            "file_name": "MultiGS-LightGBM.zip",
        }, {
            "title":"MultiGS-XGBoost",
            "title_en":"MultiGS-XGBoost",
            "description": "基于 XGBoost/GBDT 的基因组预测工具。",
            "description_en": "Genomic prediction tool based on XGBoost/GBDT",
            "context": "采用 XGBoost 或梯度提升树（GBDT）机器学习算法进行基因组预测，自动捕捉 SNP 间的非线性互作效应，支持正则化防止过拟合，输出表型预测值、模型性能指标、SNP 特征重要性排序及决策树可视化。",
            "context_en": "Performs genomic prediction using XGBoost or Gradient Boosting Decision Tree (GBDT) machine learning algorithms to automatically capture non-linear interactions between SNPs, supports regularization to prevent overfitting, outputs phenotype predictions, model performance metrics, SNP feature importance rankings, and decision tree visualization.",
            "category": gs_id,
            "version": "V1.0.0",
            "file_name": "MultiGS-XGBoost.zip",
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