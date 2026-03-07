# App plugins server

## How to run

```bash
git clone git@codeup.aliyun.com:681f22647641ba6f861ee46c/personalAI/app-plugins.git

cd app-plugin

pip install -r requirements.txt

python main.py
```

## Add plugin data to database

```bash

cd initial
python 1.addplugin.py

```

## delpoy

```bash
# 构建镜像
docker build -f ./Dockerfile -t personal-ai-plugin:1.0.0.0607 .

# 安装依赖
docker run --rm  -v `pwd`:/app -w /app personal-ai-plugin:1.0.0.0607 /bin/sh -c "python -m venv venv && source venv/bin/activate && pip install -r requirements.txt"

# 执行文件
docker run --rm  -v `pwd`:/app -w /app personal-ai-plugin:1.0.0.0607 /bin/sh -c "source venv/bin/activate && cd initial && python 1.addplugin.py"

# 创建并启动容器(第一次启动)
docker run -p 8080:8000 -v ./:/app --name personal-ai-plugin personal-ai-plugin:1.0.0.0607

```

## Export table data

```bash

sqlite3 -header -csv app_plugins.db "SELECT * FROM Plugin;" > plugin.csv

```

## 如何更新插件平台

```bash
1. 将zip包上传到服务器目录
2. 更新服务器代码
3. 进入容器内更新数据库
```
