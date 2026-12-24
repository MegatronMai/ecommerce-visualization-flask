# 电商销售数据可视化分析系统

## 本地运行

1. 使用 Python 3.10 或更高版本。
2. 执行 `pip install -r requirements.txt`。
3. 可选：执行 `python analysis_and_visualization.py` 重新生成图表。
4. 执行 `python app.py`。
5. 浏览器访问 `http://127.0.0.1:5000`。

## 云端部署

项目已加入 Render、Docker 与通用 Gunicorn 部署配置，并提供 `/health` 健康检查。将项目推送到 GitHub 后，可在 Render 中选择 Blueprint 并导入仓库；平台会读取 `render.yaml` 自动完成构建和启动。

数据为课程要求允许的电商模拟数据，固定随机种子为 20261221，共 1,200 条记录、15 个字段；生成逻辑与限制详见实验报告。
