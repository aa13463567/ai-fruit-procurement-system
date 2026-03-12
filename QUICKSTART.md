# 🚀 快速开始指南

## 第一步：安装 Python 环境

确保已安装 Python 3.8 或更高版本：

```bash
python --version
```

如未安装，请访问 https://www.python.org/downloads/ 下载安装。

---

## 第二步：创建虚拟环境（推荐）

```bash
cd E:\ai-fruit-procurement-system

python -m venv venv

# Windows 激活
venv\Scripts\activate

# 确认激活成功（命令行前应显示 (venv)）
```

---

## 第三步：安装依赖

```bash
pip install -r requirements.txt
```

**依赖说明：**
- `pandas` - 数据处理
- `numpy` - 数值计算
- `scikit-learn` - 机器学习
- `prophet` - 时间序列预测（Facebook 开源）
- `streamlit` - 可视化 Dashboard
- `faker` - 模拟数据生成
- `beautifulsoup4` - 网页爬虫
- `requests` - HTTP 请求
- `pymysql` - MySQL 数据库连接
- `schedule` - 定时任务
- `matplotlib` - 图表绘制
- `seaborn` - 统计图表

---

## 第四步：运行系统

### 方式一：一键启动（推荐）

双击 `run.bat` 文件，系统将自动：
1. 初始化数据库
2. 生成模拟数据
3. 采集市场价格
4. 清洗和处理数据
5. 运行预测模型
6. 计算供应商评分
7. 生成风险预警
8. 启动 Dashboard

### 方式二：分步执行

```bash
# 1. 初始化数据库
python database\init_db.py

# 2. 生成模拟数据
python database\generate_fake_data.py

# 3. 采集市场数据
python crawler\market_price_spider.py

# 4. 清洗数据
python scripts\clean_data.py

# 5. 特征工程
python scripts\feature_engineering.py

# 6. 价格预测
python models\price_forecast_prophet.py

# 7. 供应商评分
python models\supplier_scoring_model.py

# 8. 风险预警
python risk\procurement_risk_alert.py

# 9. 生成报告
python reports\generate_report.py

# 10. 启动 Dashboard
streamlit run dashboard\app.py
```

---

## 第五步：访问 Dashboard

系统启动后，浏览器自动打开或手动访问：

**http://localhost:8501**

### Dashboard 功能：
- 📊 **总览** - 关键指标、顶级供应商、最新预警
- 📈 **价格预测** - 未来 30 天价格趋势
- 🏆 **供应商评分** - 供应商排名和分级
- ⚠️ **风险预警** - 各类风险详情和建议
- 📁 **原始数据** - 查看原始采购数据

---

## 常见问题

### Q1: Prophet 安装失败
```bash
# 尝试先安装 Cython
pip install Cython
pip install prophet
```

### Q2: 端口 8501 被占用
```bash
# 修改启动命令，使用其他端口
streamlit run dashboard\app.py --server.port 8502
```

### Q3: 中文乱码
确保系统编码为 UTF-8，或在 run.bat 开头添加：
```batch
chcp 65001
```

### Q4: 数据文件找不到
确保先运行了数据生成脚本：
```bash
python database\generate_fake_data.py
```

---

## 项目结构

```
ai-fruit-procurement-system/
│
├── run.bat                  # 一键启动脚本
├── requirements.txt         # Python 依赖
├── README.md               # 项目说明
├── .gitignore              # Git 忽略文件
│
├── config/
│   └── config.json         # 系统配置
│
├── database/
│   ├── init_db.py          # 数据库初始化
│   └── generate_fake_data.py  # 模拟数据生成
│
├── crawler/
│   └── market_price_spider.py  # 价格爬虫
│
├── data/
│   ├── raw/               # 原始数据
│   ├── clean/             # 清洗后数据
│   └── model/             # 模型输出
│
├── scripts/
│   ├── clean_data.py      # 数据清洗
│   └── feature_engineering.py  # 特征工程
│
├── models/
│   ├── price_forecast_prophet.py  # 价格预测
│   └── supplier_scoring_model.py  # 供应商评分
│
├── risk/
│   └── procurement_risk_alert.py  # 风险预警
│
├── dashboard/
│   └── app.py             # 可视化界面
│
└── reports/
    └── generate_report.py  # 报告生成
```

---

## 下一步

1. **查看模拟数据** - 打开 `data/raw/procurement_data.csv` 查看生成的数据
2. **运行系统** - 双击 `run.bat` 启动完整流程
3. **访问 Dashboard** - 在浏览器中查看可视化结果
4. **对接真实数据** - 修改 `crawler/market_price_spider.py` 接入真实 API
5. **定制模型** - 根据实际需求调整预测和评分算法

---

**祝使用愉快！** 🍎

如有问题，请查看 README.md 或联系开发团队。
