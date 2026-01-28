"""Finnhub API tools for real-time stock data and news."""
import os
import requests
from datetime import datetime, timedelta
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

FINNHUB_KEY = os.getenv("FINHUB")
BASE_URL = "https://finnhub.io/api/v1"


@tool
def get_finnhub_quote(symbol: str) -> dict:
    """Get real-time stock quote from Finnhub.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

    Returns:
        Dictionary containing current price, change, high, low, and previous close.
    """
    url = f"{BASE_URL}/quote"
    params = {
        "symbol": symbol,
        "token": FINNHUB_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if data.get("c") == 0 and data.get("h") == 0:
        return {"error": f"No quote data found for symbol: {symbol}"}

    return {
        "symbol": symbol,
        "current_price": data.get("c"),
        "change": data.get("d"),
        "percent_change": data.get("dp"),
        "high": data.get("h"),
        "low": data.get("l"),
        "open": data.get("o"),
        "previous_close": data.get("pc"),
        "timestamp": data.get("t")
    }


@tool
def get_company_news(symbol: str, days_back: int = 7) -> dict:
    """Get recent news articles for a company.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        days_back: Number of days to look back for news (default 7)

    Returns:
        Dictionary containing list of news articles with headlines, summaries, and sources.
    """
    url = f"{BASE_URL}/company-news"
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days_back)

    params = {
        "symbol": symbol,
        "from": start_date.strftime("%Y-%m-%d"),
        "to": end_date.strftime("%Y-%m-%d"),
        "token": FINNHUB_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if not data:
        return {"error": f"No news found for symbol: {symbol}"}

    articles = []
    for article in data[:10]:
        articles.append({
            "headline": article.get("headline"),
            "summary": article.get("summary"),
            "source": article.get("source"),
            "url": article.get("url"),
            "datetime": datetime.fromtimestamp(article.get("datetime", 0)).strftime("%Y-%m-%d %H:%M:%S"),
            "category": article.get("category")
        })

    return {"symbol": symbol, "articles": articles}


@tool
def get_finnhub_company_profile(symbol: str) -> dict:
    """Get company profile from Finnhub.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

    Returns:
        Dictionary containing company name, industry, market cap, and other details.
    """
    url = f"{BASE_URL}/stock/profile2"
    params = {
        "symbol": symbol,
        "token": FINNHUB_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if not data:
        return {"error": f"No company profile found for symbol: {symbol}"}

    return {
        "symbol": symbol,
        "name": data.get("name"),
        "country": data.get("country"),
        "currency": data.get("currency"),
        "exchange": data.get("exchange"),
        "industry": data.get("finnhubIndustry"),
        "ipo_date": data.get("ipo"),
        "market_cap": data.get("marketCapitalization"),
        "shares_outstanding": data.get("shareOutstanding"),
        "website": data.get("weburl"),
        "logo": data.get("logo"),
        "phone": data.get("phone")
    }


@tool
def get_recommendation_trends(symbol: str) -> dict:
    """Get analyst recommendation trends for a stock.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

    Returns:
        Dictionary containing buy, sell, hold recommendations over recent months.
    """
    url = f"{BASE_URL}/stock/recommendation"
    params = {
        "symbol": symbol,
        "token": FINNHUB_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if not data:
        return {"error": f"No recommendation data found for symbol: {symbol}"}

    recommendations = []
    for rec in data[:6]:
        recommendations.append({
            "period": rec.get("period"),
            "strong_buy": rec.get("strongBuy"),
            "buy": rec.get("buy"),
            "hold": rec.get("hold"),
            "sell": rec.get("sell"),
            "strong_sell": rec.get("strongSell")
        })

    return {"symbol": symbol, "recommendations": recommendations}


@tool
def get_earnings_surprises(symbol: str) -> dict:
    """Get historical earnings surprises for a company.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

    Returns:
        Dictionary containing actual vs estimated earnings for recent quarters.
    """
    url = f"{BASE_URL}/stock/earnings"
    params = {
        "symbol": symbol,
        "token": FINNHUB_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if not data:
        return {"error": f"No earnings data found for symbol: {symbol}"}

    earnings = []
    for e in data[:8]:
        actual = e.get("actual")
        estimate = e.get("estimate")
        surprise = None
        surprise_percent = None
        if actual is not None and estimate is not None and estimate != 0:
            surprise = actual - estimate
            surprise_percent = (surprise / abs(estimate)) * 100

        earnings.append({
            "period": e.get("period"),
            "actual_eps": actual,
            "estimated_eps": estimate,
            "surprise": surprise,
            "surprise_percent": surprise_percent
        })

    return {"symbol": symbol, "earnings": earnings}
