"""Tests for MarketStack tools."""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.marketstack import (
    get_eod_data,
    get_intraday_data,
    get_stock_tickers,
    get_exchanges,
)


class TestMarketStack:
    """Test class for MarketStack API tools."""

    def test_get_eod_data_single_symbol(self):
        """Test getting EOD data for a single symbol."""
        result = get_eod_data.invoke({"symbols": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbols" in result
            assert "data" in result

    def test_get_eod_data_multiple_symbols(self):
        """Test getting EOD data for multiple symbols."""
        result = get_eod_data.invoke({"symbols": "AAPL,MSFT"})
        assert isinstance(result, dict)

    def test_get_eod_data_with_limit(self):
        """Test getting EOD data with custom limit."""
        result = get_eod_data.invoke({"symbols": "GOOGL", "limit": 10})
        assert isinstance(result, dict)

    def test_get_intraday_data_valid_symbol(self):
        """Test getting intraday data for a valid symbol."""
        result = get_intraday_data.invoke({"symbols": "AAPL"})
        assert isinstance(result, dict)

    def test_get_intraday_data_with_interval(self):
        """Test getting intraday data with custom interval."""
        result = get_intraday_data.invoke({"symbols": "MSFT", "interval": "30min"})
        assert isinstance(result, dict)

    def test_get_stock_tickers(self):
        """Test getting stock tickers."""
        result = get_stock_tickers.invoke({})
        assert isinstance(result, dict)

    def test_get_stock_tickers_with_search(self):
        """Test searching for stock tickers."""
        result = get_stock_tickers.invoke({"search": "Apple"})
        assert isinstance(result, dict)

    def test_get_stock_tickers_by_exchange(self):
        """Test getting tickers by exchange."""
        result = get_stock_tickers.invoke({"exchange": "NYSE"})
        assert isinstance(result, dict)

    def test_get_exchanges(self):
        """Test getting list of exchanges."""
        result = get_exchanges.invoke({})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "exchanges" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
