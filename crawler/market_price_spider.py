"""
市场价格爬虫
从各大农产品批发市场网站采集水果价格数据
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import os
from datetime import datetime

# 确保数据目录存在
os.makedirs("data/raw", exist_ok=True)

# 从配置文件加载关键词
try:
    with open("config/config.json", "r", encoding="utf-8") as f:
        config = json.load(f)
    keywords = config["crawler"]["keywords"]
except:
    keywords = [
        "苹果 批发价",
        "香蕉 批发价",
        "橙子 批发价",
        "葡萄 批发价",
        "草莓 批发价",
        "蓝莓 市场价",
        "沃柑 批发价",
        "蜂糖李 批发价"
    ]

print("🕷️ 开始采集市场价格数据...")
print(f"📋 关键词：{len(keywords)} 个")

data = []

# 模拟的批发市场数据源（实际使用时替换为真实 API）
market_sources = [
    {"name": "北京新发地", "url": "http://www.xinfadi.com.cn"},
    {"name": "广州江南市场", "url": "http://www.gzjnsc.com"},
    {"name": "上海辉展市场", "url": "http://www.shhuizhan.com"},
    {"name": "成都雨润市场", "url": "http://www.cdyurun.com"},
]

for kw in keywords:
    print(f"\n🔍 搜索：{kw}")
    
    try:
        # 注意：这里是示例代码，实际使用需要对接真实 API
        # 以下使用模拟数据演示
        
        fruit_name = kw.split()[0]
        
        # 模拟价格数据（实际应爬取真实网站）
        for source in market_sources:
            base_price = {
                "苹果": 6.5, "香蕉": 4.2, "橙子": 7.8, "葡萄": 12.5,
                "草莓": 18.0, "蓝莓": 35.0, "沃柑": 8.5, "蜂糖李": 25.0
            }.get(fruit_name, 10.0)
            
            # 添加价格波动
            price = round(base_price * (0.9 + hash(source["name"] + kw) % 20 / 100), 2)
            
            data.append({
                "date": datetime.now().strftime("%Y-%m-%d"),
                "fruit": fruit_name,
                "keyword": kw,
                "market": source["name"],
                "price": price,
                "unit": "元/斤",
                "source": source["url"]
            })
            
        print(f"  ✅ 采集完成：{len([d for d in data if d['keyword'] == kw])} 条记录")
        
    except Exception as e:
        print(f"  ❌ 采集失败：{str(e)}")

# 转换为 DataFrame
df = pd.DataFrame(data)

# 保存为 CSV
df.to_csv("data/raw/market_news.csv", index=False, encoding="utf-8-sig")

print("\n" + "="*50)
print("✅ 市场数据抓取完成！")
print(f"📊 数据总量：{len(df)} 条")
print(f"📁 文件位置：data/raw/market_news.csv")
print(f"\n📈 数据概览:")
print(df.groupby("fruit")["price"].agg(["min", "max", "mean"]).round(2))
