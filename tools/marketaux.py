"""MarketAux API tools for stock market news."""
import os
import requests
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

MARKETAUX_KEY = os.getenv("MarketAux")
BASE_URL = "https://api.marketaux.com/v1"


@tool
def get_stock_news(symbols: str, limit: int = 10) -> dict:
    """Get latest news for specific stock symbols.

    Args:
        symbols: Comma-separated stock symbols (e.g., 'AAPL,MSFT,GOOGL')
        limit: Number of articles to return (default 10, max 50)

    Returns:
        Dictionary containing news articles with titles, descriptions, and sentiment.
    """
    url = f"{BASE_URL}/news/all"
    params = {
        "symbols": symbols,
        "limit": min(limit, 50),
        "api_token": MARKETAUX_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code}"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error" in data:
        return {"error": data.get("error", {}).get("message", "Unknown error")}

    if "data" not in data or not data["data"]:
        return {"error": f"No news found for symbols: {symbols}"}

    articles = []
    for article in data["data"]:
        entities = article.get("entities", [])
        sentiment = None
        for entity in entities:
            if entity.get("symbol") in symbols.split(","):
                sentiment = entity.get("sentiment_score")
                break

        articles.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "source": article.get("source"),
            "url": article.get("url"),
            "published_at": article.get("published_at"),
            "sentiment_score": sentiment,
            "relevance_score": article.get("relevance_score")
        })

    return {"symbols": symbols, "articles": articles}


@tool
def get_market_news(filter_entities: bool = True, limit: int = 10) -> dict:
    """Get general market news.

    Args:
        filter_entities: Whether to include only articles with identified entities (default True)
        limit: Number of articles to return (default 10, max 50)

    Returns:
        Dictionary containing general market news articles.
    """
    url = f"{BASE_URL}/news/all"
    params = {
        "filter_entities": str(filter_entities).lower(),
        "limit": min(limit, 50),
        "api_token": MARKETAUX_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code}"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error" in data:
        return {"error": data.get("error", {}).get("message", "Unknown error")}

    if "data" not in data or not data["data"]:
        return {"error": "No market news found"}

    articles = []
    for article in data["data"]:
        mentioned_symbols = []
        for entity in article.get("entities", []):
            if entity.get("symbol"):
                mentioned_symbols.append(entity.get("symbol"))

        articles.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "source": article.get("source"),
            "url": article.get("url"),
            "published_at": article.get("published_at"),
            "mentioned_symbols": mentioned_symbols[:5]
        })

    return {"articles": articles}


@tool
def get_news_by_industry(industries: str, limit: int = 10) -> dict:
    """Get news filtered by industry sectors.

    Args:
        industries: Comma-separated industries (e.g., 'Technology,Healthcare,Financial')
        limit: Number of articles to return (default 10, max 50)

    Returns:
        Dictionary containing industry-specific news articles.
    """
    url = f"{BASE_URL}/news/all"
    params = {
        "industries": industries,
        "limit": min(limit, 50),
        "api_token": MARKETAUX_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code}"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error" in data:
        return {"error": data.get("error", {}).get("message", "Unknown error")}

    if "data" not in data or not data["data"]:
        return {"error": f"No news found for industries: {industries}"}

    articles = []
    for article in data["data"]:
        articles.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "source": article.get("source"),
            "url": article.get("url"),
            "published_at": article.get("published_at")
        })

    return {"industries": industries, "articles": articles}
