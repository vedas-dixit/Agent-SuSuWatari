"""Twelve Data API tools for stock prices and technical indicators."""
import os
import requests
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

TWELVE_DATA_KEY = os.getenv("TwelveData")
BASE_URL = "https://api.twelvedata.com"


@tool
def get_realtime_price(symbol: str) -> dict:
    """Get real-time price for a stock or forex pair.

    Args:
        symbol: Stock ticker (e.g., 'AAPL') or forex pair (e.g., 'EUR/USD')

    Returns:
        Dictionary containing current price and timestamp.
    """
    url = f"{BASE_URL}/price"
    params = {
        "symbol": symbol,
        "apikey": TWELVE_DATA_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "code" in data:
        return {"error": data.get("message", f"Error fetching price for {symbol}")}

    return {
        "symbol": symbol,
        "price": data.get("price")
    }


@tool
def get_time_series(symbol: str, interval: str = "1day", outputsize: int = 30) -> dict:
    """Get time series data for a stock.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        interval: Time interval - '1min', '5min', '15min', '30min', '45min', '1h', '2h', '4h', '1day', '1week', '1month'
        outputsize: Number of data points to return (default 30)

    Returns:
        Dictionary containing OHLCV time series data.
    """
    url = f"{BASE_URL}/time_series"
    params = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": outputsize,
        "apikey": TWELVE_DATA_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "code" in data:
        return {"error": data.get("message", f"Error fetching time series for {symbol}")}

    if "values" not in data:
        return {"error": f"No time series data found for {symbol}"}

    values = []
    for v in data["values"]:
        values.append({
            "datetime": v.get("datetime"),
            "open": v.get("open"),
            "high": v.get("high"),
            "low": v.get("low"),
            "close": v.get("close"),
            "volume": v.get("volume")
        })

    return {
        "symbol": symbol,
        "interval": interval,
        "values": values
    }


@tool
def get_sma(symbol: str, interval: str = "1day", time_period: int = 20, outputsize: int = 30) -> dict:
    """Get Simple Moving Average (SMA) for a stock.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        interval: Time interval (e.g., '1day', '1week')
        time_period: Number of periods for SMA calculation (default 20)
        outputsize: Number of data points to return (default 30)

    Returns:
        Dictionary containing SMA values over time.
    """
    url = f"{BASE_URL}/sma"
    params = {
        "symbol": symbol,
        "interval": interval,
        "time_period": time_period,
        "outputsize": outputsize,
        "apikey": TWELVE_DATA_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "code" in data:
        return {"error": data.get("message", f"Error fetching SMA for {symbol}")}

    if "values" not in data:
        return {"error": f"No SMA data found for {symbol}"}

    values = []
    for v in data["values"]:
        values.append({
            "datetime": v.get("datetime"),
            "sma": v.get("sma")
        })

    return {
        "symbol": symbol,
        "indicator": "SMA",
        "time_period": time_period,
        "values": values
    }


@tool
def get_rsi(symbol: str, interval: str = "1day", time_period: int = 14, outputsize: int = 30) -> dict:
    """Get Relative Strength Index (RSI) for a stock.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        interval: Time interval (e.g., '1day', '1week')
        time_period: Number of periods for RSI calculation (default 14)
        outputsize: Number of data points to return (default 30)

    Returns:
        Dictionary containing RSI values over time. RSI > 70 is overbought, < 30 is oversold.
    """
    url = f"{BASE_URL}/rsi"
    params = {
        "symbol": symbol,
        "interval": interval,
        "time_period": time_period,
        "outputsize": outputsize,
        "apikey": TWELVE_DATA_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "code" in data:
        return {"error": data.get("message", f"Error fetching RSI for {symbol}")}

    if "values" not in data:
        return {"error": f"No RSI data found for {symbol}"}

    values = []
    for v in data["values"]:
        values.append({
            "datetime": v.get("datetime"),
            "rsi": v.get("rsi")
        })

    return {
        "symbol": symbol,
        "indicator": "RSI",
        "time_period": time_period,
        "values": values
    }


@tool
def get_macd(symbol: str, interval: str = "1day", outputsize: int = 30) -> dict:
    """Get MACD (Moving Average Convergence Divergence) for a stock.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        interval: Time interval (e.g., '1day', '1week')
        outputsize: Number of data points to return (default 30)

    Returns:
        Dictionary containing MACD, signal line, and histogram values.
    """
    url = f"{BASE_URL}/macd"
    params = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": outputsize,
        "apikey": TWELVE_DATA_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "code" in data:
        return {"error": data.get("message", f"Error fetching MACD for {symbol}")}

    if "values" not in data:
        return {"error": f"No MACD data found for {symbol}"}

    values = []
    for v in data["values"]:
        values.append({
            "datetime": v.get("datetime"),
            "macd": v.get("macd"),
            "macd_signal": v.get("macd_signal"),
            "macd_hist": v.get("macd_hist")
        })

    return {
        "symbol": symbol,
        "indicator": "MACD",
        "values": values
    }


@tool
def get_bbands(symbol: str, interval: str = "1day", time_period: int = 20, outputsize: int = 30) -> dict:
    """Get Bollinger Bands for a stock.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        interval: Time interval (e.g., '1day', '1week')
        time_period: Number of periods for calculation (default 20)
        outputsize: Number of data points to return (default 30)

    Returns:
        Dictionary containing upper band, middle band, and lower band values.
    """
    url = f"{BASE_URL}/bbands"
    params = {
        "symbol": symbol,
        "interval": interval,
        "time_period": time_period,
        "outputsize": outputsize,
        "apikey": TWELVE_DATA_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "code" in data:
        return {"error": data.get("message", f"Error fetching Bollinger Bands for {symbol}")}

    if "values" not in data:
        return {"error": f"No Bollinger Bands data found for {symbol}"}

    values = []
    for v in data["values"]:
        values.append({
            "datetime": v.get("datetime"),
            "upper_band": v.get("upper_band"),
            "middle_band": v.get("middle_band"),
            "lower_band": v.get("lower_band")
        })

    return {
        "symbol": symbol,
        "indicator": "Bollinger Bands",
        "time_period": time_period,
        "values": values
    }
