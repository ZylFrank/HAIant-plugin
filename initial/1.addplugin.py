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
    "title":"基因组选择育种智能体",
    "description":"基于基因组数据的选择育种智能体，提供精准的育种建议。",
    "context":"""
### 一些初始化配置
- 软件在启动之前需要下载并启动ollama，并且安装相应的大模型。
- 下载模型
> ollama pull qwen3:14b
- 更改ollama模型文件的环境变量
```bash
# 移动model文件到D盘
C:\\Users\\Yunlong\\.ollama\\models -> D:\\ollama
# 修改系统环境变量
[System.Environment]::SetEnvironmentVariable("OLLAMA_MODELS", "D:\\ollama\\models", "User")
# 重启ollama
# 检查
ollama list
```
    """,
    "version":"V1.0.0",
    "file_name":"GS-plugin.zip",
}, {
    "title":"精准设计育种智能体",
    "description":"基于精准设计育种智能体，提供精准的育种建议。",
    "context":"""### 一些初始化配置
- 软件在启动之前需要下载并启动ollama，并且安装相应的大模型。
- 下载模型
> ollama pull qwen3:14b
- 更改ollama模型文件的环境变量
    -移动model文件到D盘: `C:\\Users\\Yunlong\\.ollama\\models -> D:\\ollama`
    - 修改系统环境变量: `[System.Environment]::SetEnvironmentVariable("OLLAMA_MODELS", "D:\\ollama\\models", "User")`
    - 重启ollama
    - 检查: `ollama list`
""",
    "version":"V1.0.0",
    "file_name":"PD-plugin.zip",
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