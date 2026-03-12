"""
可视化 Dashboard
使用 Streamlit 构建交互式决策界面
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import os

# 页面配置
st.set_page_config(
    page_title="AI 水果采购决策系统",
    page_icon="🍎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义样式
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .alert-high {
        background: #fee;
        border-left: 4px solid #e74c3c;
        padding: 15px;
        margin: 10px 0;
    }
    .alert-medium {
        background: #fff3cd;
        border-left: 4px solid #f39c12;
        padding: 15px;
        margin: 10px 0;
    }
    .alert-low {
        background: #d4edda;
        border-left: 4px solid #27ae60;
        padding: 15px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# 标题
st.title("🍎 AI 水果采购决策系统")
st.markdown("---")

# 侧边栏
st.sidebar.header("📋 导航")
page = st.sidebar.selectbox(
    "选择页面",
    ["📊 总览", "📈 价格预测", "🏆 供应商评分", "⚠️ 风险预警", "📁 原始数据"]
)

st.sidebar.markdown("---")
st.sidebar.info(f"最后更新：{datetime.now().strftime('%Y-%m-%d %H:%M')}")

# 加载数据函数
@st.cache_data
def load_data():
    data = {}
    
    try:
        data["price_forecast"] = pd.read_csv("data/model/price_forecast.csv")
    except:
        data["price_forecast"] = None
    
    try:
        data["supplier_score"] = pd.read_csv("data/model/supplier_score.csv")
    except:
        data["supplier_score"] = None
    
    try:
        data["risk_alert"] = pd.read_csv("data/model/risk_alert.csv")
    except:
        data["risk_alert"] = None
    
    try:
        data["procurement"] = pd.read_csv("data/clean/feature_data.csv")
    except:
        data["procurement"] = None
    
    return data

# 加载数据
data = load_data()

# ==================== 总览页面 ====================
if page == "📊 总览":
    st.header("📊 系统总览")
    
    # 指标卡片
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if data["procurement"] is not None:
            st.metric("采购记录", f"{len(data['procurement']):,}条")
        else:
            st.metric("采购记录", "暂无数据")
    
    with col2:
        if data["supplier_score"] is not None:
            st.metric("供应商", f"{len(data['supplier_score'])}家")
        else:
            st.metric("供应商", "暂无数据")
    
    with col3:
        if data["price_forecast"] is not None:
            current_price = data["price_forecast"]["yhat"].iloc[-1] if "yhat" in data["price_forecast"].columns else 0
            st.metric("当前预测价格", f"¥{current_price:.2f}")
        else:
            st.metric("当前预测价格", "暂无数据")
    
    with col4:
        if data["risk_alert"] is not None:
            high_risk = len(data["risk_alert"][data["risk_alert"]["risk_level"] == "高"]) if len(data["risk_alert"]) > 0 else 0
            st.metric("高风险预警", high_risk)
        else:
            st.metric("高风险预警", 0)
    
    st.markdown("---")
    
    # 快速洞察
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🏆 顶级供应商")
        if data["supplier_score"] is not None:
            top_suppliers = data["supplier_score"].nlargest(5, "composite_score")
            st.dataframe(
                top_suppliers[["supplier", "composite_score", "level", "avg_price", "avg_quality"]],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("暂无供应商数据")
    
    with col2:
        st.subheader("⚠️ 最新预警")
        if data["risk_alert"] is not None and len(data["risk_alert"]) > 0:
            recent_alerts = data["risk_alert"].head(5)
            for _, row in recent_alerts.iterrows():
                alert_class = "alert-high" if row["risk_level"] == "高" else "alert-medium" if row["risk_level"] == "中" else "alert-low"
                st.markdown(f"""
                <div class="{alert_class}">
                    <strong>[{row['risk_type']}]</strong> {row['description']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.success("✅ 当前无风险预警")

# ==================== 价格预测页面 ====================
elif page == "📈 价格预测":
    st.header("📈 价格预测")
    
    if data["price_forecast"] is not None:
        # 价格趋势图
        st.subheader("未来 30 天价格趋势")
        
        df = data["price_forecast"].copy()
        df["ds"] = pd.to_datetime(df["ds"])
        
        # 绘制折线图
        st.line_chart(
            df.set_index("ds")[["yhat"]],
            use_container_width=True
        )
        
        # 预测数据表
        st.subheader("预测数据详情")
        st.dataframe(
            df.head(30),
            use_container_width=True
        )
        
        # 价格洞察
        if "yhat" in df.columns and len(df) > 1:
            current = df["yhat"].iloc[-1]
            future = df["yhat"].iloc[-1] if len(df) > 0 else 0
            trend = "📈 上涨" if future > current else "📉 下跌" if future < current else "➡️ 平稳"
            st.info(f"价格趋势：{trend}")
    else:
        st.warning("暂无价格预测数据，请先运行价格预测模型")

# ==================== 供应商评分页面 ====================
elif page == "🏆 供应商评分":
    st.header("🏆 供应商评分")
    
    if data["supplier_score"] is not None:
        # 供应商分级统计
        st.subheader("供应商分级分布")
        
        if "level" in data["supplier_score"].columns:
            level_counts = data["supplier_score"]["level"].value_counts()
            st.bar_chart(level_counts)
        
        # 供应商排名
        st.subheader("供应商排名")
        
        display_cols = ["supplier", "composite_score", "level", "avg_price", "avg_quality", "total_quantity"]
        available_cols = [c for c in display_cols if c in data["supplier_score"].columns]
        
        st.dataframe(
            data["supplier_score"][available_cols].sort_values("composite_score", ascending=False),
            use_container_width=True,
            hide_index=True
        )
        
        # 供应商详情
        st.subheader("🔍 供应商详情查询")
        supplier_names = data["supplier_score"]["supplier"].unique()
        selected_supplier = st.selectbox("选择供应商", supplier_names)
        
        if selected_supplier:
            supplier_detail = data["supplier_score"][data["supplier_score"]["supplier"] == selected_supplier].iloc[0]
            st.json(supplier_detail.to_dict())
    else:
        st.warning("暂无供应商评分数据，请先运行供应商评分模型")

# ==================== 风险预警页面 ====================
elif page == "⚠️ 风险预警":
    st.header("⚠️ 风险预警")
    
    if data["risk_alert"] is not None and len(data["risk_alert"]) > 0:
        # 风险统计
        col1, col2, col3 = st.columns(3)
        
        high_count = len(data["risk_alert"][data["risk_alert"]["risk_level"] == "高"]) if "risk_level" in data["risk_alert"].columns else 0
        medium_count = len(data["risk_alert"][data["risk_alert"]["risk_level"] == "中"]) if "risk_level" in data["risk_alert"].columns else 0
        low_count = len(data["risk_alert"][data["risk_alert"]["risk_level"] == "低"]) if "risk_level" in data["risk_alert"].columns else 0
        
        col1.metric("高风险", high_count)
        col2.metric("中风险", medium_count)
        col3.metric("低风险", low_count)
        
        st.markdown("---")
        
        # 风险列表
        st.subheader("风险详情")
        
        for _, row in data["risk_alert"].iterrows():
            if row["risk_level"] == "高":
                st.error(f"**[{row['risk_type']}]** {row['description']}")
                st.caption(f"{row['detail']}")
                st.success(f"💡 建议：{row['suggestion']}")
            elif row["risk_level"] == "中":
                st.warning(f"**[{row['risk_type']}]** {row['description']}")
                st.caption(f"{row['detail']}")
                st.info(f"💡 建议：{row['suggestion']}")
            else:
                st.info(f"**[{row['risk_type']}]** {row['description']}")
                st.caption(f"{row['detail']}")
                st.success(f"💡 建议：{row['suggestion']}")
            
            st.markdown("---")
    else:
        st.success("✅ 当前无风险预警，系统运行正常！")

# ==================== 原始数据页面 ====================
elif page == "📁 原始数据":
    st.header("📁 原始数据查看")
    
    if data["procurement"] is not None:
        st.subheader("采购数据")
        st.dataframe(
            data["procurement"].head(100),
            use_container_width=True
        )
        
        st.info(f"共 {len(data['procurement'])} 条记录，显示前 100 条")
    else:
        st.warning("暂无原始数据")

# 页脚
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #7f8c8d;">
    AI 水果采购决策系统 | BettaFish Team | Powered by Streamlit
</div>
""", unsafe_allow_html=True)
