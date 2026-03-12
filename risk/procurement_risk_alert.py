"""
采购风险预警系统
监测价格异常、质量风险、供应风险等
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime

# 确保输出目录存在
os.makedirs("data/model", exist_ok=True)

print("⚠️  开始风险预警分析...")

# 读取相关数据
print("\n📂 读取数据...")
price_forecast = pd.read_csv("data/model/price_forecast.csv")
supplier_score = pd.read_csv("data/model/supplier_score.csv")
procurement = pd.read_csv("data/clean/feature_data.csv")

print(f"  价格预测数据：{len(price_forecast)} 条")
print(f"  供应商评分数据：{len(supplier_score)} 家")
print(f"  采购数据：{len(procurement)} 条")

# 风险预警结果
risk_alerts = []

# ==================== 1. 价格风险预警 ====================
print("\n1️⃣ 价格风险预警...")

# 加载配置
try:
    import json
    with open("config/config.json", "r", encoding="utf-8") as f:
        config = json.load(f)
    price_high_threshold = config["risk"]["price_threshold_high"]
    price_low_threshold = config["risk"]["price_threshold_low"]
except:
    price_high_threshold = 50
    price_low_threshold = 5

# 检测高价风险
high_price_items = price_forecast[price_forecast["yhat"] > price_high_threshold]
for _, row in high_price_items.head(10).iterrows():
    risk_alerts.append({
        "alert_date": datetime.now().strftime("%Y-%m-%d"),
        "risk_type": "价格风险",
        "risk_level": "高",
        "description": f"预测价格超过警戒线 ¥{price_high_threshold}",
        "detail": f"日期：{row['ds']}, 预测价格：¥{row['yhat']:.2f}",
        "suggestion": "考虑提前采购或寻找替代供应商"
    })

print(f"  发现高价风险：{len(high_price_items)} 条")

# ==================== 2. 供应商风险预警 ====================
print("\n2️⃣ 供应商风险预警...")

# D 级供应商风险
d_level_suppliers = supplier_score[supplier_score["level"].str.contains("D 级")]
for _, row in d_level_suppliers.iterrows():
    risk_alerts.append({
        "alert_date": datetime.now().strftime("%Y-%m-%d"),
        "risk_type": "供应商风险",
        "risk_level": "高",
        "description": f"供应商评级过低",
        "detail": f"供应商：{row['supplier']}, 评分：{row['composite_score']:.2f}, 等级：{row['level']}",
        "suggestion": "减少采购量或寻找替代供应商"
    })

# 质量波动大的供应商
quality_unstable = supplier_score[supplier_score["quality_std"] > 0.5]
for _, row in quality_unstable.iterrows():
    risk_alerts.append({
        "alert_date": datetime.now().strftime("%Y-%m-%d"),
        "risk_type": "质量风险",
        "risk_level": "中",
        "description": f"供应商质量波动较大",
        "detail": f"供应商：{row['supplier']}, 质量标准差：{row['quality_std']:.2f}",
        "suggestion": "加强进货检验，要求质量稳定"
    })

print(f"  发现供应商风险：{len(d_level_suppliers)} 家")
print(f"  发现质量波动风险：{len(quality_unstable)} 家")

# ==================== 3. 供应稳定性风险 ====================
print("\n3️⃣ 供应稳定性风险...")

# 检查近期采购量下降
procurement["date"] = pd.to_datetime(procurement["date"])
recent_30d = procurement[procurement["date"] >= (procurement["date"].max() - pd.Timedelta(days=30))]
previous_30d = procurement[(procurement["date"] < procurement["date"].max() - pd.Timedelta(days=30)) & 
                           (procurement["date"] >= procurement["date"].max() - pd.Timedelta(days=60))]

recent_qty = recent_30d.groupby("supplier")["quantity"].sum()
previous_qty = previous_30d.groupby("supplier")["quantity"].sum()

for supplier in recent_qty.index:
    if supplier in previous_qty.index:
        change_rate = (recent_qty[supplier] - previous_qty[supplier]) / (previous_qty[supplier] + 0.01)
        if change_rate < -0.5:  # 下降超过 50%
            risk_alerts.append({
                "alert_date": datetime.now().strftime("%Y-%m-%d"),
                "risk_type": "供应风险",
                "risk_level": "中",
                "description": f"供应商供货量大幅下降",
                "detail": f"供应商：{supplier}, 下降幅度：{abs(change_rate)*100:.1f}%",
                "suggestion": "联系供应商了解情况，准备备选方案"
            })

print(f"  发现供应稳定性风险：{len([a for a in risk_alerts if a['risk_type'] == '供应风险'])} 家")

# ==================== 4. 季节性风险 ====================
print("\n4️⃣ 季节性风险...")

# 检查应季水果
current_month = datetime.now().month
seasonal_risks = {
    "冬季": ["草莓", "沃柑", "橙子"],
    "春季": ["草莓", "樱桃", "枇杷"],
    "夏季": ["西瓜", "葡萄", "蜂糖李", "蓝莓"],
    "秋季": ["苹果", "梨", "葡萄", "柿子"]
}

season_names = {1: "冬季", 2: "春季", 3: "夏季", 4: "秋季"}
current_season = season_names.get((current_month % 12 // 3) + 1, "未知")

print(f"  当前季节：{current_season}")

# ==================== 保存风险预警结果 ====================
risk_df = pd.DataFrame(risk_alerts)

if len(risk_df) > 0:
    risk_df.to_csv("data/model/risk_alert.csv", index=False, encoding="utf-8-sig")
    print(f"\n" + "="*50)
    print("✅ 风险预警完成！")
    print(f"📁 文件位置：data/model/risk_alert.csv")
    print(f"⚠️  总预警数：{len(risk_df)} 条")
    print(f"\n📊 风险分布:")
    print(risk_df.groupby(["risk_type", "risk_level"]).size().to_string())
else:
    # 无风险时也保存一个空文件
    risk_df = pd.DataFrame(columns=["alert_date", "risk_type", "risk_level", "description", "detail", "suggestion"])
    risk_df.to_csv("data/model/risk_alert.csv", index=False, encoding="utf-8-sig")
    print(f"\n" + "="*50)
    print("✅ 风险预警完成！")
    print(f"📁 文件位置：data/model/risk_alert.csv")
    print(f"✅ 当前无重大风险预警")

# 生成风险摘要
summary = {
    "check_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "total_alerts": len(risk_df),
    "high_risk": len(risk_df[risk_df["risk_level"] == "高"]) if len(risk_df) > 0 else 0,
    "medium_risk": len(risk_df[risk_df["risk_level"] == "中"]) if len(risk_df) > 0 else 0,
    "low_risk": len(risk_df[risk_df["risk_level"] == "低"]) if len(risk_df) > 0 else 0
}

pd.DataFrame([summary]).to_csv("data/model/risk_summary.csv", index=False)
print(f"\n📋 风险摘要已保存至：data/model/risk_summary.csv")
