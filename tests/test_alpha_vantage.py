"""Tests for Alpha Vantage tools."""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.alpha_vantage import get_stock_quote, get_company_overview, get_daily_prices


class TestAlphaVantage:
    """Test class for Alpha Vantage API tools."""

    def test_get_stock_quote_valid_symbol(self):
        """Test getting stock quote for a valid symbol."""
        result = get_stock_quote.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result or "price" in result

    def test_get_stock_quote_invalid_symbol(self):
        """Test getting stock quote for an invalid symbol."""
        result = get_stock_quote.invoke({"symbol": "INVALIDXYZ123"})
        assert isinstance(result, dict)

    def test_get_company_overview_valid_symbol(self):
        """Test getting company overview for a valid symbol."""
        result = get_company_overview.invoke({"symbol": "MSFT"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result or "name" in result

    def test_get_daily_prices_valid_symbol(self):
        """Test getting daily prices for a valid symbol."""
        result = get_daily_prices.invoke({"symbol": "GOOGL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result or "prices" in result

    def test_get_daily_prices_with_outputsize(self):
        """Test getting daily prices with compact outputsize."""
        result = get_daily_prices.invoke({"symbol": "AAPL", "outputsize": "compact"})
        assert isinstance(result, dict)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
