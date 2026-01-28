"""Tests for MarketAux tools."""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.marketaux import (
    get_stock_news,
    get_market_news,
    get_news_by_industry,
)


class TestMarketAux:
    """Test class for MarketAux API tools."""

    def test_get_stock_news_single_symbol(self):
        """Test getting news for a single stock symbol."""
        result = get_stock_news.invoke({"symbols": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbols" in result
            assert "articles" in result

    def test_get_stock_news_multiple_symbols(self):
        """Test getting news for multiple stock symbols."""
        result = get_stock_news.invoke({"symbols": "AAPL,MSFT,GOOGL"})
        assert isinstance(result, dict)

    def test_get_stock_news_with_limit(self):
        """Test getting stock news with custom limit."""
        result = get_stock_news.invoke({"symbols": "TSLA", "limit": 5})
        assert isinstance(result, dict)

    def test_get_market_news(self):
        """Test getting general market news."""
        result = get_market_news.invoke({})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "articles" in result

    def test_get_market_news_no_filter(self):
        """Test getting market news without entity filter."""
        result = get_market_news.invoke({"filter_entities": False})
        assert isinstance(result, dict)

    def test_get_news_by_industry_technology(self):
        """Test getting news for technology industry."""
        result = get_news_by_industry.invoke({"industries": "Technology"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "industries" in result
            assert "articles" in result

    def test_get_news_by_industry_multiple(self):
        """Test getting news for multiple industries."""
        result = get_news_by_industry.invoke({"industries": "Technology,Healthcare"})
        assert isinstance(result, dict)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
