"""MarketStack API tools for stock market data."""
import os
import requests
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

MARKETSTACK_KEY = os.getenv("MarketStack")
BASE_URL = "http://api.marketstack.com/v1"


@tool
def get_eod_data(symbols: str, limit: int = 30) -> dict:
    """Get end-of-day stock data for one or more symbols.

    Args:
        symbols: Comma-separated stock symbols (e.g., 'AAPL' or 'AAPL,MSFT,GOOGL')
        limit: Number of data points per symbol (default 30)

    Returns:
        Dictionary containing end-of-day OHLCV data.
    """
    url = f"{BASE_URL}/eod"
    params = {
        "access_key": MARKETSTACK_KEY,
        "symbols": symbols,
        "limit": limit
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error" in data:
        return {"error": data.get("error", {}).get("message", "Unknown error")}

    if "data" not in data or not data["data"]:
        return {"error": f"No EOD data found for symbols: {symbols}"}

    prices = []
    for item in data["data"]:
        prices.append({
            "symbol": item.get("symbol"),
            "date": item.get("date"),
            "open": item.get("open"),
            "high": item.get("high"),
            "low": item.get("low"),
            "close": item.get("close"),
            "volume": item.get("volume"),
            "adj_close": item.get("adj_close"),
            "exchange": item.get("exchange")
        })

    return {"symbols": symbols, "data": prices}


@tool
def get_intraday_data(symbols: str, interval: str = "1hour", limit: int = 48) -> dict:
    """Get intraday stock data for one or more symbols.

    Args:
        symbols: Comma-separated stock symbols (e.g., 'AAPL' or 'AAPL,MSFT')
        interval: Time interval - '1min', '5min', '10min', '15min', '30min', '1hour'
        limit: Number of data points (default 48)

    Returns:
        Dictionary containing intraday OHLCV data.
    """
    url = f"{BASE_URL}/intraday"
    params = {
        "access_key": MARKETSTACK_KEY,
        "symbols": symbols,
        "interval": interval,
        "limit": limit
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error" in data:
        return {"error": data.get("error", {}).get("message", "Unknown error")}

    if "data" not in data or not data["data"]:
        return {"error": f"No intraday data found for symbols: {symbols}"}

    prices = []
    for item in data["data"]:
        prices.append({
            "symbol": item.get("symbol"),
            "date": item.get("date"),
            "open": item.get("open"),
            "high": item.get("high"),
            "low": item.get("low"),
            "close": item.get("close"),
            "volume": item.get("volume"),
            "exchange": item.get("exchange")
        })

    return {"symbols": symbols, "interval": interval, "data": prices}


@tool
def get_stock_tickers(search: str = None, exchange: str = None, limit: int = 50) -> dict:
    """Search for stock tickers.

    Args:
        search: Search query for ticker symbols or company names (optional)
        exchange: Filter by exchange code (e.g., 'NYSE', 'NASDAQ') (optional)
        limit: Number of results to return (default 50)

    Returns:
        Dictionary containing matching stock tickers and their details.
    """
    url = f"{BASE_URL}/tickers"
    params = {
        "access_key": MARKETSTACK_KEY,
        "limit": limit
    }
    if search:
        params["search"] = search
    if exchange:
        params["exchange"] = exchange

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error" in data:
        return {"error": data.get("error", {}).get("message", "Unknown error")}

    if "data" not in data or not data["data"]:
        return {"error": "No tickers found"}

    tickers = []
    for item in data["data"]:
        tickers.append({
            "symbol": item.get("symbol"),
            "name": item.get("name"),
            "exchange": item.get("stock_exchange", {}).get("acronym"),
            "exchange_name": item.get("stock_exchange", {}).get("name"),
            "country": item.get("stock_exchange", {}).get("country")
        })

    return {"tickers": tickers}


@tool
def get_exchanges() -> dict:
    """Get list of supported stock exchanges.

    Returns:
        Dictionary containing list of exchanges with their details.
    """
    url = f"{BASE_URL}/exchanges"
    params = {
        "access_key": MARKETSTACK_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error" in data:
        return {"error": data.get("error", {}).get("message", "Unknown error")}

    if "data" not in data or not data["data"]:
        return {"error": "No exchanges found"}

    exchanges = []
    for item in data["data"]:
        exchanges.append({
            "acronym": item.get("acronym"),
            "name": item.get("name"),
            "mic": item.get("mic"),
            "country": item.get("country"),
            "city": item.get("city"),
            "timezone": (item.get("timezone") or {}).get("timezone")
        })

    return {"exchanges": exchanges}
