import statsmodels.api as sm


def calculate_fund_style_exposure(analysis_df, fund_id, target_date):
    """
    计算单只基金在特定日期的Barra风格因子和行业因子暴露。

    参数:
    analysis_df: 合并了持仓和股票因子数据的DataFrame
    fund_id: 需要分析的基金ID，例如 'FUND01'
    target_date: 需要分析的日期，例如 '2024-03-31'

    返回:
    style_exposure: 风格因子暴露的Series
    industry_exposure: 行业因子暴露的Series
    """
    # 1. 筛选特定基金、特定日期的持仓数据
    fund_holdings = analysis_df[
        (analysis_df['fund_id'] == fund_id) &
        (analysis_df['date'] == target_date)
        ].copy()

    if fund_holdings.empty:
        print(f"警告: 未找到基金 {fund_id} 在日期 {target_date} 的持仓数据。")
        return None, None

    # 2. 计算风格因子暴露 (加权平均)
    # 风格因子暴露 = 各股票持仓权重 * 该股票的因子暴露值
    style_exposure = {}
    for factor in factor_names:  # factor_names 来自之前的代码：['Size', 'Beta', ...]
        # 计算加权平均因子暴露
        weighted_exposure = (fund_holdings['weight'] * fund_holdings[factor]).sum()
        style_exposure[factor] = weighted_exposure

    # 3. 计算行业暴露 (持仓权重的加总)
    industry_exposure = fund_holdings.groupby('industry')['weight'].sum()

    # 转换为Series以便后续分析
    style_exposure_series = pd.Series(style_exposure)
    industry_exposure_series = industry_exposure

    return style_exposure_series, industry_exposure_series


# 使用示例：计算第一只基金在第一个季度的暴露
sample_fund = fund_ids[0]  # 例如 'FUND00'
sample_date = dates[0]  # 例如 '2024-03-31'

style_exp, industry_exp = calculate_fund_style_exposure(analysis_df, sample_fund, sample_date)

print("=" * 50)
print(f"基金 {sample_fund} 在 {sample_date} 的风格因子暴露:")
print(style_exp.round(4))
print(f"\n行业配置暴露 (前5):")
print(industry_exp.round(4).nlargest(5))
print("=" * 50)