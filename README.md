# 🍎 AI 水果采购决策系统

> 基于机器学习的智能采购决策平台

## 项目目标

### 解决问题
- 多产区采购数据分散
- 市场价格变化快
- 供应商质量参差不齐
- 决策依赖经验

### 系统能力
- ✅ 市场价格爬虫
- ✅ 采购数据分析
- ✅ 价格预测
- ✅ 供应商评分
- ✅ 风险预警
- ✅ 可视化决策系统

## 快速启动

```bash
# 双击运行
run.bat
```

## 系统架构

```
数据采集层 → 数据存储层 → 数据处理层 → 机器学习层 → 可视化决策层
```

## 技术栈

- Python
- Pandas
- Scikit-learn
- Prophet
- BeautifulSoup
- SQLite
- Streamlit

## 项目结构

```
ai-fruit-procurement-system
│
├─ run.bat                 # 一键启动脚本
├─ requirements.txt        # 依赖包
├─ README.md              # 说明文档
│
├─ config/
│ └─ config.json          # 配置文件
│
├─ database/
│ ├─ init_db.py           # 数据库初始化
│ └─ generate_fake_data.py # 模拟数据生成
│
├─ crawler/
│ └─ market_price_spider.py # 价格爬虫
│
├─ data/
│ ├─ raw/                 # 原始数据
│ ├─ clean/               # 清洗后数据
│ └─ model/               # 模型输出
│
├─ scripts/
│ ├─ clean_data.py        # 数据清洗
│ └─ feature_engineering.py # 特征工程
│
├─ models/
│ ├─ price_forecast_prophet.py # 价格预测
│ └─ supplier_scoring_model.py # 供应商评分
│
├─ risk/
│ └─ procurement_risk_alert.py # 风险预警
│
├─ dashboard/
│ └─ app.py               # 可视化界面
│
└─ reports/
  └─ generate_report.py   # 报告生成
```

## 使用说明

1. 安装依赖：`pip install -r requirements.txt`
2. 运行系统：`run.bat`
3. 访问 Dashboard：`http://localhost:8501`
