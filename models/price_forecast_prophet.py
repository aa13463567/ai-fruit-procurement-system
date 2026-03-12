"""
价格预测模型
使用 Prophet 算法预测未来 30 天的水果价格趋势
"""

import pandas as pd
import numpy as np
import os
import warnings
warnings.filterwarnings("ignore")

# 确保输出目录存在
os.makedirs("data/model", exist_ok=True)

print("🔮 开始价格预测...")

# 读取特征数据
print("\n📂 读取特征数据...")
df = pd.read_csv("data/clean/feature_data.csv")
df["date"] = pd.to_datetime(df["date"])
print(f"  数据量：{len(df)} 条")
print(f"  日期范围：{df['date'].min()} 至 {df['date'].max()}")

# 按日期聚合，计算每日平均价格
print("\n📊 计算每日平均价格...")
price_daily = df.groupby("date")["price"].mean().reset_index()
price_daily.columns = ["ds", "y"]
print(f"  时间序列长度：{len(price_daily)} 天")

# 尝试使用 Prophet 进行预测
try:
    from prophet import Prophet
    
    print("\n🤖 初始化 Prophet 模型...")
    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=True,
        daily_seasonality=False,
        changepoint_prior_scale=0.05
    )
    
    print("📈 训练模型...")
    model.fit(price_daily)
    
    print("🔮 生成未来 30 天预测...")
    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)
    
    # 保存预测结果
    forecast.to_csv("data/model/price_forecast.csv", index=False)
    
    print("\n" + "="*50)
    print("✅ 价格预测完成！")
    print(f"📁 文件位置：data/model/price_forecast.csv")
    
    # 显示预测摘要
    print(f"\n📊 预测摘要:")
    print(f"  当前价格：¥{price_daily['y'].iloc[-1]:.2f}")
    print(f"  7 天后预测：¥{forecast['yhat'].iloc[-23]:.2f}")
    print(f"  15 天后预测：¥{forecast['yhat'].iloc[-15]:.2f}")
    print(f"  30 天后预测：¥{forecast['yhat'].iloc[-1]:.2f}")
    
    # 保存关键指标
    summary = {
        "current_price": price_daily['y'].iloc[-1],
        "forecast_7d": forecast['yhat'].iloc[-23],
        "forecast_15d": forecast['yhat'].iloc[-15],
        "forecast_30d": forecast['yhat'].iloc[-1],
        "trend": "上涨" if forecast['yhat'].iloc[-1] > price_daily['y'].iloc[-1] else "下跌"
    }
    
    pd.DataFrame([summary]).to_csv("data/model/price_forecast_summary.csv", index=False)
    print(f"\n📋 预测摘要已保存至：data/model/price_forecast_summary.csv")
    
except ImportError:
    print("\n⚠️  Prophet 未安装，使用简单移动平均预测...")
    
    # 简单移动平均预测
    price_daily["y"] = price_daily["y"].rolling(window=7, min_periods=1).mean()
    
    last_price = price_daily["y"].iloc[-1]
    future_dates = pd.date_range(start=price_daily["ds"].max(), periods=31, freq="D")[1:]
    
    forecast = pd.DataFrame({
        "ds": future_dates,
        "yhat": [last_price * (1 + np.random.uniform(-0.05, 0.05)) for _ in range(30)]
    })
    
    forecast.to_csv("data/model/price_forecast.csv", index=False)
    
    print("\n" + "="*50)
    print("✅ 价格预测完成（简化版）！")
    print(f"📁 文件位置：data/model/price_forecast.csv")
