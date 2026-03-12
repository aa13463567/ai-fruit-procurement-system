"""
数据库初始化脚本
创建采购数据表、市场价格表、供应商评分表
"""

import sqlite3
import os

# 确保数据库目录存在
os.makedirs("database", exist_ok=True)

# 连接数据库
conn = sqlite3.connect("database/procurement.db")
cursor = conn.cursor()

# 创建采购数据表
cursor.execute("""
CREATE TABLE IF NOT EXISTS procurement_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    region TEXT NOT NULL,
    fruit TEXT NOT NULL,
    supplier TEXT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    quantity INTEGER NOT NULL,
    quality_score DECIMAL(3,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# 创建市场价格表
cursor.execute("""
CREATE TABLE IF NOT EXISTS market_price (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    fruit TEXT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    source TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# 创建供应商评分表
cursor.execute("""
CREATE TABLE IF NOT EXISTS supplier_score (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier TEXT NOT NULL UNIQUE,
    score DECIMAL(5,2) NOT NULL,
    level TEXT,
    total_quantity INTEGER,
    avg_quality DECIMAL(3,2),
    avg_price DECIMAL(10,2),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# 创建索引
cursor.execute("CREATE INDEX IF NOT EXISTS idx_procurement_date ON procurement_data(date)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_procurement_fruit ON procurement_data(fruit)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_procurement_supplier ON procurement_data(supplier)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_market_date ON market_price(date)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_market_fruit ON market_price(fruit)")

conn.commit()
conn.close()

print("✅ 数据库初始化完成！")
print("📁 数据库文件：database/procurement.db")
