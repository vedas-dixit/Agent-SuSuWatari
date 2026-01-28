"""Tests for Finnhub tools."""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.finnhub import (
    get_finnhub_quote,
    get_company_news,
    get_finnhub_company_profile,
    get_recommendation_trends,
    get_earnings_surprises,
)


class TestFinnhub:
    """Test class for Finnhub API tools."""

    def test_get_finnhub_quote_valid_symbol(self):
        """Test getting quote for a valid symbol."""
        result = get_finnhub_quote.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "current_price" in result

    def test_get_finnhub_quote_invalid_symbol(self):
        """Test getting quote for an invalid symbol."""
        result = get_finnhub_quote.invoke({"symbol": "INVALIDXYZ123"})
        assert isinstance(result, dict)

    def test_get_company_news_valid_symbol(self):
        """Test getting company news for a valid symbol."""
        result = get_company_news.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "articles" in result

    def test_get_company_news_with_days_back(self):
        """Test getting company news with custom days_back."""
        result = get_company_news.invoke({"symbol": "MSFT", "days_back": 3})
        assert isinstance(result, dict)

    def test_get_finnhub_company_profile_valid_symbol(self):
        """Test getting company profile for a valid symbol."""
        result = get_finnhub_company_profile.invoke({"symbol": "GOOGL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "name" in result or "industry" in result

    def test_get_recommendation_trends_valid_symbol(self):
        """Test getting recommendation trends for a valid symbol."""
        result = get_recommendation_trends.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "recommendations" in result

    def test_get_earnings_surprises_valid_symbol(self):
        """Test getting earnings surprises for a valid symbol."""
        result = get_earnings_surprises.invoke({"symbol": "MSFT"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "earnings" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
