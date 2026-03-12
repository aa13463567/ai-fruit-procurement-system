"""
特征工程脚本
从原始数据中提取有用特征用于模型训练
"""

import pandas as pd
import numpy as np
import os

# 确保输出目录存在
os.makedirs("data/clean", exist_ok=True)

print("🔧 开始特征工程...")

# 读取清洗后的数据
print("\n📂 读取清洗数据...")
df = pd.read_csv("data/clean/clean_procurement.csv")
df["date"] = pd.to_datetime(df["date"])
print(f"  数据量：{len(df)} 条")

# 1. 时间特征
print("\n1️⃣ 提取时间特征...")
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["dayofweek"] = df["date"].dt.dayofweek  # 0=周一，6=周日
df["quarter"] = df["date"].dt.quarter

# 2. 季节特征
print("2️⃣ 提取季节特征...")
df["season"] = df["month"] % 12 // 3 + 1  # 1=春，2=夏，3=秋，4=冬

# 季节名称映射
season_names = {1: "春季", 2: "夏季", 3: "秋季", 4: "冬季"}
df["season_name"] = df["season"].map(season_names)

# 3. 是否周末
print("3️⃣ 提取周末特征...")
df["is_weekend"] = df["dayofweek"].apply(lambda x: 1 if x >= 5 else 0)

# 4. 是否月初/月中/月末
print("4️⃣ 提取月度周期特征...")
df["month_period"] = pd.cut(df["day"], bins=[0, 10, 20, 31], labels=["月初", "月中", "月末"])

# 5. 价格统计特征（按水果分组）
print("5️⃣ 计算价格统计特征...")
fruit_stats = df.groupby("fruit")["price"].agg(["mean", "std", "min", "max"]).reset_index()
fruit_stats.columns = ["fruit", "fruit_price_mean", "fruit_price_std", "fruit_price_min", "fruit_price_max"]
df = df.merge(fruit_stats, on="fruit", how="left")

# 6. 价格相对水平
print("6️⃣ 计算价格相对水平...")
df["price_vs_mean"] = df["price"] / df["fruit_price_mean"]  # >1 表示高于平均

# 7. 供应商统计特征
print("7️⃣ 计算供应商统计特征...")
supplier_stats = df.groupby("supplier").agg({
    "price": "mean",
    "quantity": "sum",
    "quality_score": "mean"
}).reset_index()
supplier_stats.columns = ["supplier", "supplier_avg_price", "supplier_total_qty", "supplier_avg_quality"]
df = df.merge(supplier_stats, on="supplier", how="left")

# 8. 地区统计特征
print("8️⃣ 计算地区统计特征...")
region_stats = df.groupby("region")["price"].mean().reset_index()
region_stats.columns = ["region", "region_avg_price"]
df = df.merge(region_stats, on="region", how="left")

# 9. 水果 - 季节交互特征
print("9️⃣ 计算水果 - 季节交互特征...")
fruit_season_stats = df.groupby(["fruit", "season"])["price"].mean().reset_index()
fruit_season_stats.columns = ["fruit", "season", "fruit_season_avg_price"]
df = df.merge(fruit_season_stats, on=["fruit", "season"], how="left")

# 保存特征数据
df["date"] = df["date"].dt.strftime("%Y-%m-%d")
df.to_csv("data/clean/feature_data.csv", index=False)

print("\n" + "="*50)
print("✅ 特征工程完成！")
print(f"📊 特征数量：{len(df.columns)} 个")
print(f"📁 文件位置：data/clean/feature_data.csv")
print(f"\n📋 特征列表:")
for col in df.columns:
    print(f"  - {col}")
