"""Stock Research Agent Tools.

This module exports all available tools for the stock research agent.
"""

from tools.alpha_vantage import (
    get_stock_quote,
    get_company_overview,
    get_daily_prices,
)

from tools.financial_modeling_prep import (
    get_income_statement,
    get_balance_sheet,
    get_cash_flow_statement,
    get_company_profile_fmp,
    get_key_metrics,
)

from tools.finnhub import (
    get_finnhub_quote,
    get_company_news,
    get_finnhub_company_profile,
    get_recommendation_trends,
    get_earnings_surprises,
)

from tools.fred import (
    get_economic_indicator,
    get_series_info,
    get_gdp_data,
    get_unemployment_rate,
    get_inflation_data,
    get_interest_rates,
)

from tools.twelve_data import (
    get_realtime_price,
    get_time_series,
    get_sma,
    get_rsi,
    get_macd,
    get_bbands,
)

from tools.marketaux import (
    get_stock_news,
    get_market_news,
    get_news_by_industry,
)

from tools.marketstack import (
    get_eod_data,
    get_intraday_data,
    get_stock_tickers,
    get_exchanges,
)


# All available tools for the agent
ALL_TOOLS = [
    # Alpha Vantage
    get_stock_quote,
    get_company_overview,
    get_daily_prices,
    # Financial Modeling Prep
    get_income_statement,
    get_balance_sheet,
    get_cash_flow_statement,
    get_company_profile_fmp,
    get_key_metrics,
    # Finnhub
    get_finnhub_quote,
    get_company_news,
    get_finnhub_company_profile,
    get_recommendation_trends,
    get_earnings_surprises,
    # FRED
    get_economic_indicator,
    get_series_info,
    get_gdp_data,
    get_unemployment_rate,
    get_inflation_data,
    get_interest_rates,
    # Twelve Data
    get_realtime_price,
    get_time_series,
    get_sma,
    get_rsi,
    get_macd,
    get_bbands,
    # MarketAux
    get_stock_news,
    get_market_news,
    get_news_by_industry,
    # MarketStack
    get_eod_data,
    get_intraday_data,
    get_stock_tickers,
    get_exchanges,
]

__all__ = [
    # Alpha Vantage
    "get_stock_quote",
    "get_company_overview",
    "get_daily_prices",
    # Financial Modeling Prep
    "get_income_statement",
    "get_balance_sheet",
    "get_cash_flow_statement",
    "get_company_profile_fmp",
    "get_key_metrics",
    # Finnhub
    "get_finnhub_quote",
    "get_company_news",
    "get_finnhub_company_profile",
    "get_recommendation_trends",
    "get_earnings_surprises",
    # FRED
    "get_economic_indicator",
    "get_series_info",
    "get_gdp_data",
    "get_unemployment_rate",
    "get_inflation_data",
    "get_interest_rates",
    # Twelve Data
    "get_realtime_price",
    "get_time_series",
    "get_sma",
    "get_rsi",
    "get_macd",
    "get_bbands",
    # MarketAux
    "get_stock_news",
    "get_market_news",
    "get_news_by_industry",
    # MarketStack
    "get_eod_data",
    "get_intraday_data",
    "get_stock_tickers",
    "get_exchanges",
    # All tools list
    "ALL_TOOLS",
]
