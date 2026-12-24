# 基于大数据的用户行为分析系统

本项目使用合成用户行为日志，按日统计活跃用户（DAU），并验证去重规则。

## 运行环境
Python 3.10+
pip install -r requirements.txt

## 运行
python src/generate_data.py
python src/main.py --input data/raw/sample_events.csv --output data/processed

## 测试
pytest -q

## 输出
- data/processed/dau_report.csv
- data/processed/abnormal_events.csv