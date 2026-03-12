"""
供应商评分模型
基于采购数据对供应商进行综合评分和分级
"""

import pandas as pd
import numpy as np
import os

# 确保输出目录存在
os.makedirs("data/model", exist_ok=True)

print("📊 开始供应商评分...")

# 读取特征数据
print("\n📂 读取特征数据...")
df = pd.read_csv("data/clean/feature_data.csv")
print(f"  数据量：{len(df)} 条")
print(f"  供应商数量：{df['supplier'].nunique()} 家")

# 按供应商聚合统计
print("\n📈 计算供应商指标...")
supplier = df.groupby("supplier").agg({
    "price": ["mean", "std", "count"],
    "quantity": ["sum", "mean"],
    "quality_score": ["mean", "std", "min", "max"],
    "date": ["min", "max"]
}).reset_index()

# 扁平化列名
supplier.columns = [
    "supplier",
    "avg_price", "price_std", "transaction_count",
    "total_quantity", "avg_quantity",
    "avg_quality", "quality_std", "min_quality", "max_quality",
    "first_date", "last_date"
]

print(f"  统计完成：{len(supplier)} 家供应商")

# 计算综合评分
print("\n🏆 计算综合评分...")

# 1. 价格得分（价格越低得分越高，归一化到 0-100）
price_min = supplier["avg_price"].min()
price_max = supplier["avg_price"].max()
supplier["price_score"] = 100 * (price_max - supplier["avg_price"]) / (price_max - price_min + 0.01)

# 2. 质量得分（质量分越高得分越高，归一化到 0-100）
quality_min = supplier["avg_quality"].min()
quality_max = supplier["avg_quality"].max()
supplier["quality_score_normalized"] = 100 * (supplier["avg_quality"] - quality_min) / (quality_max - quality_min + 0.01)

# 3. 供应量得分（供应量越大得分越高，归一化到 0-100）
qty_min = supplier["total_quantity"].min()
qty_max = supplier["total_quantity"].max()
supplier["quantity_score"] = 100 * (supplier["total_quantity"] - qty_min) / (qty_max - qty_min + 0.01)

# 4. 稳定性得分（价格波动越小得分越高）
price_std_max = supplier["price_std"].max()
supplier["stability_score"] = 100 * (1 - supplier["price_std"] / (price_std_max + 0.01))

# 5. 综合评分（加权平均）
# 权重：质量 40%，价格 30%，供应量 20%，稳定性 10%
supplier["composite_score"] = (
    supplier["quality_score_normalized"] * 0.4 +
    supplier["price_score"] * 0.3 +
    supplier["quantity_score"] * 0.2 +
    supplier["stability_score"] * 0.1
)

# 供应商分级
print("\n📋 供应商分级...")
def grade_supplier(score):
    if score >= 80:
        return "A 级 (核心供应商)"
    elif score >= 60:
        return "B 级 (备选供应商)"
    elif score >= 40:
        return "C 级 (观察供应商)"
    else:
        return "D 级 (风险供应商)"

supplier["level"] = supplier["composite_score"].apply(grade_supplier)

# 排序
supplier = supplier.sort_values("composite_score", ascending=False)

# 保存结果
supplier.to_csv("data/model/supplier_score.csv", index=False, encoding="utf-8-sig")

print("\n" + "="*50)
print("✅ 供应商评分完成！")
print(f"📁 文件位置：data/model/supplier_score.csv")

# 显示评分摘要
print(f"\n📊 供应商评分摘要:")
print(f"\n{'供应商':<12} {'综合得分':>10} {'等级':<15} {'平均价格':>10} {'平均质量':>10} {'交易量':>10}")
print("-" * 70)
for _, row in supplier.head(10).iterrows():
    print(f"{row['supplier']:<12} {row['composite_score']:>10.2f} {row['level']:<15} ¥{row['avg_price']:>9.2f} {row['avg_quality']:>10.2f} {row['transaction_count']:>10}")

# 保存分级统计
level_summary = supplier.groupby("level").size().reset_index(name="count")
level_summary.to_csv("data/model/supplier_level_summary.csv", index=False)
print(f"\n📋 分级统计已保存至：data/model/supplier_level_summary.csv")
