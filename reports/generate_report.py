"""
生成采购分析报告
输出 HTML 格式的综合分析报告
"""

import pandas as pd
import os
from datetime import datetime

# 确保输出目录存在
os.makedirs("reports", exist_ok=True)

print("📝 开始生成分析报告...")

# 读取各模块输出
print("\n📂 读取数据...")

try:
    price_forecast = pd.read_csv("data/model/price_forecast.csv")
    print(f"  ✅ 价格预测数据：{len(price_forecast)} 条")
except:
    price_forecast = None
    print(f"  ⚠️  价格预测数据：未找到")

try:
    supplier_score = pd.read_csv("data/model/supplier_score.csv")
    print(f"  ✅ 供应商评分数据：{len(supplier_score)} 家")
except:
    supplier_score = None
    print(f"  ⚠️  供应商评分数据：未找到")

try:
    risk_alert = pd.read_csv("data/model/risk_alert.csv")
    print(f"  ✅ 风险预警数据：{len(risk_alert)} 条")
except:
    risk_alert = None
    print(f"  ⚠️  风险预警数据：未找到")

try:
    procurement = pd.read_csv("data/clean/feature_data.csv")
    print(f"  ✅ 采购数据：{len(procurement)} 条")
except:
    procurement = None
    print(f"  ⚠️  采购数据：未找到")

# 生成 HTML 报告
print("\n📄 生成 HTML 报告...")

html = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>水果采购分析报告</title>
    <style>
        body {{
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .container {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            border-left: 4px solid #3498db;
            padding-left: 10px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background: #3498db;
            color: white;
        }}
        tr:nth-child(even) {{
            background: #f8f9fa;
        }}
        .alert-high {{
            background: #fee;
            border-left: 4px solid #e74c3c;
            padding: 15px;
            margin: 10px 0;
        }}
        .alert-medium {{
            background: #fff3cd;
            border-left: 4px solid #f39c12;
            padding: 15px;
            margin: 10px 0;
        }}
        .alert-low {{
            background: #d4edda;
            border-left: 4px solid #27ae60;
            padding: 15px;
            margin: 10px 0;
        }}
        .summary-card {{
            display: inline-block;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px 30px;
            border-radius: 10px;
            margin: 10px;
            min-width: 150px;
        }}
        .summary-card h3 {{
            margin: 0;
            font-size: 14px;
            opacity: 0.9;
        }}
        .summary-card p {{
            margin: 10px 0 0 0;
            font-size: 28px;
            font-weight: bold;
        }}
        .footer {{
            text-align: center;
            color: #7f8c8d;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #eee;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🍎 水果采购分析报告</h1>
        <p>生成时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        
        <h2>📊 数据概览</h2>
        <div>
"""

# 添加摘要卡片
if procurement is not None:
    html += f"""
            <div class="summary-card">
                <h3>采购记录</h3>
                <p>{len(procurement):,}</p>
            </div>
    """

if supplier_score is not None:
    html += f"""
            <div class="summary-card">
                <h3>供应商数量</h3>
                <p>{len(supplier_score)}</p>
            </div>
    """

if risk_alert is not None:
    high_risk = len(risk_alert[risk_alert["risk_level"] == "高"]) if len(risk_alert) > 0 else 0
    html += f"""
            <div class="summary-card">
                <h3>高风险预警</h3>
                <p>{high_risk}</p>
            </div>
    """

html += """
        </div>
"""

# 价格预测部分
if price_forecast is not None:
    html += """
        <h2>📈 价格预测</h2>
        <p>未来 30 天价格趋势预测（基于 Prophet 模型）</p>
    """
    html += price_forecast.head(15).to_html(index=False, border=0, classes="data-table")
    html += "<br>"

# 供应商评分部分
if supplier_score is not None:
    html += """
        <h2>🏆 供应商评分排名</h2>
        <p>综合评分基于：价格 (30%)、质量 (40%)、供应量 (20%)、稳定性 (10%)</p>
    """
    # 只显示关键列
    supplier_display = supplier_score[["supplier", "composite_score", "level", "avg_price", "avg_quality", "total_quantity"]].head(10)
    supplier_display.columns = ["供应商", "综合得分", "等级", "平均价格", "平均质量", "总采购量"]
    html += supplier_display.to_html(index=False, border=0, classes="data-table")
    html += "<br>"

# 风险预警部分
if risk_alert is not None and len(risk_alert) > 0:
    html += """
        <h2>⚠️  风险预警</h2>
    """
    for _, row in risk_alert.iterrows():
        alert_class = f"alert-{row['risk_level'].lower()}"
        if row['risk_level'] == "高":
            alert_class = "alert-high"
        elif row['risk_level'] == "中":
            alert_class = "alert-medium"
        else:
            alert_class = "alert-low"
        
        html += f"""
        <div class="{alert_class}">
            <strong>[{row['risk_type']}]</strong> {row['risk_level']}风险<br>
            {row['description']}<br>
            <small>{row['detail']}</small><br>
            <strong>建议：</strong>{row['suggestion']}
        </div>
        """
else:
    html += """
        <h2>⚠️  风险预警</h2>
        <div class="alert-low">
            ✅ 当前无重大风险预警
        </div>
    """

html += f"""
        <div class="footer">
            <p>AI 水果采购决策系统 | BettaFish Team | {datetime.now().strftime("%Y")}</p>
        </div>
    </div>
</body>
</html>
"""

# 保存报告
with open("reports/report.html", "w", encoding="utf-8") as f:
    f.write(html)

print("\n" + "="*50)
print("✅ 报告生成完成！")
print(f"📁 文件位置：reports/report.html")
print(f"🌐 可用浏览器打开查看")
