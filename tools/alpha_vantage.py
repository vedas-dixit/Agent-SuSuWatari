"""Alpha Vantage API tools for stock data."""
import os
import requests
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

ALPHA_VANTAGE_KEY = os.getenv("Alpha_Vantage_key")
BASE_URL = "https://www.alphavantage.co/query"


@tool
def get_stock_quote(symbol: str) -> dict:
    """Get real-time stock quote for a given symbol.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')

    Returns:
        Dictionary containing current price, volume, and price changes.
    """
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": ALPHA_VANTAGE_KEY
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "Global Quote" not in data or not data["Global Quote"]:
        return {"error": f"No quote data found for symbol: {symbol}"}

    quote = data["Global Quote"]
    return {
        "symbol": quote.get("01. symbol"),
        "price": quote.get("05. price"),
        "open": quote.get("02. open"),
        "high": quote.get("03. high"),
        "low": quote.get("04. low"),
        "volume": quote.get("06. volume"),
        "previous_close": quote.get("08. previous close"),
        "change": quote.get("09. change"),
        "change_percent": quote.get("10. change percent")
    }


@tool
def get_company_overview(symbol: str) -> dict:
    """Get company overview including financials and description.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

    Returns:
        Dictionary containing company description, sector, market cap, P/E ratio, etc.
    """
    params = {
        "function": "OVERVIEW",
        "symbol": symbol,
        "apikey": ALPHA_VANTAGE_KEY
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if not data or "Symbol" not in data:
        return {"error": f"No company data found for symbol: {symbol}"}

    return {
        "symbol": data.get("Symbol"),
        "name": data.get("Name"),
        "description": data.get("Description"),
        "sector": data.get("Sector"),
        "industry": data.get("Industry"),
        "market_cap": data.get("MarketCapitalization"),
        "pe_ratio": data.get("PERatio"),
        "eps": data.get("EPS"),
        "dividend_yield": data.get("DividendYield"),
        "52_week_high": data.get("52WeekHigh"),
        "52_week_low": data.get("52WeekLow"),
        "50_day_ma": data.get("50DayMovingAverage"),
        "200_day_ma": data.get("200DayMovingAverage"),
        "beta": data.get("Beta"),
        "profit_margin": data.get("ProfitMargin"),
        "revenue_ttm": data.get("RevenueTTM")
    }


@tool
def get_daily_prices(symbol: str, outputsize: str = "compact") -> dict:
    """Get daily historical stock prices.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
        outputsize: 'compact' returns last 100 data points, 'full' returns 20+ years

    Returns:
        Dictionary containing daily OHLCV data.
    """
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "outputsize": outputsize,
        "apikey": ALPHA_VANTAGE_KEY
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "Time Series (Daily)" not in data:
        return {"error": f"No daily data found for symbol: {symbol}"}

    time_series = data["Time Series (Daily)"]
    prices = []
    for date, values in list(time_series.items())[:30]:
        prices.append({
            "date": date,
            "open": values["1. open"],
            "high": values["2. high"],
            "low": values["3. low"],
            "close": values["4. close"],
            "volume": values["5. volume"]
        })

    return {
        "symbol": symbol,
        "prices": prices
    }
