"""
生成模拟采购数据
生成 10 万条历史采购记录用于测试和模型训练
"""

import pandas as pd
import numpy as np
from faker import Faker
import os
from datetime import datetime, timedelta

# 确保数据目录存在
os.makedirs("data/raw", exist_ok=True)

fake = Faker('zh_CN')

# 配置参数
regions = ["贵州", "云南", "广西", "新疆", "四川", "陕西", "山东", "广东"]
fruits = ["蜂糖李", "蓝莓", "沃柑", "苹果", "葡萄", "香蕉", "草莓", "橙子"]
suppliers = [
    "阳光果业", "绿源农场", "山地果园", "西域果品",
    "丰收农业", "绿色生态", "优质果源", "天然果园",
    "精品水果", "诚信供应商"
]

# 水果基础价格（用于生成更合理的价格）
fruit_base_prices = {
    "蜂糖李": 25, "蓝莓": 35, "沃柑": 8, "苹果": 6,
    "葡萄": 12, "香蕉": 4, "草莓": 18, "橙子": 7
}

# 水果季节系数（影响价格）
fruit_seasons = {
    "蜂糖李": {"summer": 0.8, "winter": 1.5},
    "蓝莓": {"summer": 0.7, "winter": 1.6},
    "沃柑": {"summer": 1.3, "winter": 0.8},
    "苹果": {"summer": 1.1, "winter": 0.9},
    "葡萄": {"summer": 0.8, "winter": 1.4},
    "香蕉": {"summer": 1.0, "winter": 1.1},
    "草莓": {"summer": 1.8, "winter": 0.7},
    "橙子": {"summer": 1.2, "winter": 0.8}
}

data = []

print("🔄 正在生成 10 万条模拟数据...")

for i in range(100000):
    # 生成随机日期（过去 2 年）
    date = fake.date_between(start_date="-2y", end_date="today")
    month = date.month
    
    # 确定季节
    if month in [6, 7, 8]:
        season = "summer"
    elif month in [12, 1, 2]:
        season = "winter"
    else:
        season = "normal"
    
    # 随机选择水果和产地
    fruit = np.random.choice(fruits)
    region = np.random.choice(regions)
    supplier = np.random.choice(suppliers)
    
    # 计算价格（考虑季节因素）
    base_price = fruit_base_prices[fruit]
    if season in fruit_seasons.get(fruit, {}):
        season_factor = fruit_seasons[fruit][season]
    else:
        season_factor = 1.0
    
    # 添加随机波动（±30%）
    price_variation = np.random.uniform(0.7, 1.3)
    price = round(base_price * season_factor * price_variation, 2)
    
    # 生成采购量（100-5000 斤）
    quantity = np.random.randint(100, 5000)
    
    # 生成质量评分（3-5 分）
    quality_score = round(np.random.uniform(3, 5), 2)
    
    row = {
        "date": date.strftime("%Y-%m-%d"),
        "region": region,
        "fruit": fruit,
        "supplier": supplier,
        "price": price,
        "quantity": quantity,
        "quality_score": quality_score
    }
    
    data.append(row)
    
    if (i + 1) % 10000 == 0:
        print(f"  已生成 {i + 1}/100000 条...")

# 转换为 DataFrame
df = pd.DataFrame(data)

# 保存为 CSV
df.to_csv("data/raw/procurement_data.csv", index=False)

print("\n✅ 模拟数据生成完成！")
print(f"📊 数据总量：{len(df)} 条")
print(f"📁 文件位置：data/raw/procurement_data.csv")
print(f"\n📈 数据概览:")
print(f"  - 日期范围：{df['date'].min()} 至 {df['date'].max()}")
print(f"  - 水果种类：{df['fruit'].nunique()} 种")
print(f"  - 供应商数：{df['supplier'].nunique()} 家")
print(f"  - 价格范围：¥{df['price'].min()} - ¥{df['price'].max()}")
print(f"  - 平均质量分：{df['quality_score'].mean():.2f}")
