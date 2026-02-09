import numpy as np
import pandas as pd
from datetime import datetime, timedelta
#第二次测试
# 设置随机种子以保证结果可复现
np.random.seed(2025)

# --- 1. 生成模拟的股票池数据 (100只股票) ---
num_stocks = 100
stock_ids = [f'STK{i:03d}' for i in range(num_stocks)]
industries = ['银行', '消费', '科技', '医药', '周期', '新能源', '军工']
industry_list = np.random.choice(industries, num_stocks)

# 生成股票的5个Barra风格因子暴露（假设已标准化，均值为0，标准差接近1）
# 因子顺序：Size(市值), Beta(市场贝塔), Momentum(动量), Earnings_Yield(盈利收益率), Volatility(波动率)
factor_exposures = np.random.randn(num_stocks, 5) * 1.0  # 模拟因子暴露
factor_names = ['Size', 'Beta', 'Momentum', 'Earnings_Yield', 'Volatility']

# 构建股票基础信息DataFrame
stock_data = pd.DataFrame({
    'stock_id': stock_ids,
    'industry': industry_list
})
for i, name in enumerate(factor_names):
    stock_data[name] = factor_exposures[:, i]

print("股票因子暴露数据示例 (前5行):")
print(stock_data.head())
print(f"\n股票数据形状: {stock_data.shape}")

# --- 2. 生成模拟的基金持仓数据 (5只基金，每季度持仓) ---
num_funds = 5
fund_ids = [f'FUND{i:02d}' for i in range(num_funds)]
dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='Q')  # 四个季度

holdings_list = []
for fund in fund_ids:
    for date in dates:
        # 每只基金随机持有30-50只股票
        holdings_num = np.random.randint(30, 51)
        held_stocks = np.random.choice(stock_ids, size=holdings_num, replace=False)
## 测试回退
        # 生成随机持仓权重（归一化）
        weights = np.random.rand(holdings_num)
        weights /= weights.sum()

        for stock, weight in zip(held_stocks, weights):
            holdings_list.append({
                'date': date,
                'fund_id': fund,
                'stock_id': stock,
                'weight': weight
            })

holdings_df = pd.DataFrame(holdings_list)
print(f"\n基金持仓记录总条数: {len(holdings_df)}")
print("基金持仓数据示例 (前5行):")
print(holdings_df.head())

# --- 3. 将持仓数据与股票因子数据合并，得到完整的分析数据集 ---
# 这是后续Barra和PCA分析的输入
analysis_df = pd.merge(holdings_df, stock_data, on='stock_id', how='left')
print(f"\n合并后的分析数据形状: {analysis_df.shape}")
print("分析数据字段:", analysis_df.columns.tolist())

print("\n✅ 模拟数据生成完毕！")
print("💡 接下来，你可以基于 `analysis_df` 这个DataFrame进行Barra风格归因和PCA分析。")