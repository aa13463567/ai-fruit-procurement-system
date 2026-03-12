@echo off
chcp 65001 >nul
echo.
echo ================================================
echo          AI 水果采购决策系统
echo          BettaFish Team
echo ================================================
echo.

echo [1/8] 初始化数据库...
python database\init_db.py
if errorlevel 1 (
    echo ❌ 数据库初始化失败
    pause
    exit /b 1
)

echo.
echo [2/8] 生成模拟采购数据...
python database\generate_fake_data.py
if errorlevel 1 (
    echo ❌ 数据生成失败
    pause
    exit /b 1
)

echo.
echo [3/8] 采集市场价格数据...
python crawler\market_price_spider.py
if errorlevel 1 (
    echo ⚠️  数据采集失败（可跳过）
)

echo.
echo [4/8] 清洗数据...
python scripts\clean_data.py
if errorlevel 1 (
    echo ❌ 数据清洗失败
    pause
    exit /b 1
)

echo.
echo [5/8] 特征工程...
python scripts\feature_engineering.py
if errorlevel 1 (
    echo ❌ 特征工程失败
    pause
    exit /b 1
)

echo.
echo [6/8] 运行预测模型...
python models\price_forecast_prophet.py
if errorlevel 1 (
    echo ⚠️  价格预测失败（可跳过）
)

echo.
echo [7/8] 供应商评分...
python models\supplier_scoring_model.py
if errorlevel 1 (
    echo ❌ 供应商评分失败
    pause
    exit /b 1
)

echo.
echo [8/8] 风险预警分析...
python risk\procurement_risk_alert.py
if errorlevel 1 (
    echo ⚠️  风险预警失败（可跳过）
)

echo.
echo ================================================
echo          数据处理完成！
echo ================================================
echo.

echo 正在启动 Dashboard...
echo.
echo 🌐 访问地址：http://localhost:8501
echo.
echo 按 Ctrl+C 停止服务
echo.

streamlit run dashboard\app.py --server.port 8501

pause
