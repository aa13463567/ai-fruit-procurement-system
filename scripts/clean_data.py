"""
数据清洗脚本
处理原始采购数据，去除异常值和重复值
"""

import pandas as pd
import os

# 确保输出目录存在
os.makedirs("data/clean", exist_ok=True)

print("🧹 开始数据清洗...")

# 读取原始数据
print("\n📂 读取原始数据...")
df = pd.read_csv("data/raw/procurement_data.csv")
print(f"  原始数据量：{len(df)} 条")

# 1. 去除重复值
print("\n1️⃣ 去除重复值...")
before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"  去除重复：{before - after} 条")

# 2. 处理异常价格（超过 200 元/斤的视为异常）
print("\n2️⃣ 处理异常价格...")
before = len(df)
df = df[df["price"] < 200]
df = df[df["price"] > 0]
after = len(df)
print(f"  去除异常价格：{before - after} 条")

# 3. 处理缺失值
print("\n3️⃣ 处理缺失值...")
before = len(df)
df = df.dropna()
after = len(df)
print(f"  去除缺失值：{before - after} 条")

# 4. 处理异常采购量
print("\n4️⃣ 处理异常采购量...")
before = len(df)
df = df[(df["quantity"] >= 50) & (df["quantity"] <= 10000)]
after = len(df)
print(f"  去除异常采购量：{before - after} 条")

# 5. 处理异常质量评分
print("\n5️⃣ 处理异常质量评分...")
before = len(df)
df = df[(df["quality_score"] >= 1) & (df["quality_score"] <= 5)]
after = len(df)
print(f"  去除异常评分：{before - after} 条")

# 6. 日期格式标准化
print("\n6️⃣ 日期格式标准化...")
df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")

# 保存清洗后的数据
df.to_csv("data/clean/clean_procurement.csv", index=False)

print("\n" + "="*50)
print("✅ 数据清洗完成！")
print(f"📊 清洗后数据量：{len(df)} 条")
print(f"📁 文件位置：data/clean/clean_procurement.csv")
print(f"\n📈 数据质量报告:")
print(f"  - 价格范围：¥{df['price'].min():.2f} - ¥{df['price'].max():.2f}")
print(f"  - 采购量范围：{df['quantity'].min()} - {df['quantity'].max()} 斤")
print(f"  - 质量评分范围：{df['quality_score'].min():.2f} - {df['quality_score'].max():.2f}")
print(f"  - 平均质量分：{df['quality_score'].mean():.2f}")
