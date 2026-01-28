"""Tests for Twelve Data tools."""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.twelve_data import (
    get_realtime_price,
    get_time_series,
    get_sma,
    get_rsi,
    get_macd,
    get_bbands,
)


class TestTwelveData:
    """Test class for Twelve Data API tools."""

    def test_get_realtime_price_valid_symbol(self):
        """Test getting real-time price for a valid symbol."""
        result = get_realtime_price.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "price" in result

    def test_get_realtime_price_forex(self):
        """Test getting real-time price for forex pair."""
        result = get_realtime_price.invoke({"symbol": "EUR/USD"})
        assert isinstance(result, dict)

    def test_get_time_series_valid_symbol(self):
        """Test getting time series for a valid symbol."""
        result = get_time_series.invoke({"symbol": "MSFT"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "values" in result

    def test_get_time_series_with_params(self):
        """Test getting time series with custom parameters."""
        result = get_time_series.invoke({"symbol": "AAPL", "interval": "1hour", "outputsize": 10})
        assert isinstance(result, dict)

    def test_get_sma_valid_symbol(self):
        """Test getting SMA for a valid symbol."""
        result = get_sma.invoke({"symbol": "GOOGL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "indicator" in result

    def test_get_rsi_valid_symbol(self):
        """Test getting RSI for a valid symbol."""
        result = get_rsi.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "indicator" in result
            assert result["indicator"] == "RSI"

    def test_get_macd_valid_symbol(self):
        """Test getting MACD for a valid symbol."""
        result = get_macd.invoke({"symbol": "TSLA"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "indicator" in result

    def test_get_bbands_valid_symbol(self):
        """Test getting Bollinger Bands for a valid symbol."""
        result = get_bbands.invoke({"symbol": "AMZN"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "indicator" in result

    def test_get_realtime_price_invalid_symbol(self):
        """Test getting real-time price for an invalid symbol."""
        result = get_realtime_price.invoke({"symbol": "INVALIDXYZ123"})
        assert isinstance(result, dict)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
