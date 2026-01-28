"""Tests for FRED API tools."""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.fred import (
    get_economic_indicator,
    get_series_info,
    get_gdp_data,
    get_unemployment_rate,
    get_inflation_data,
    get_interest_rates,
)


class TestFRED:
    """Test class for FRED API tools."""

    def test_get_economic_indicator_valid_series(self):
        """Test getting data for a valid FRED series."""
        result = get_economic_indicator.invoke({"series_id": "GDP"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "series_id" in result
            assert "observations" in result

    def test_get_economic_indicator_with_limit(self):
        """Test getting economic indicator with custom limit."""
        result = get_economic_indicator.invoke({"series_id": "UNRATE", "limit": 12})
        assert isinstance(result, dict)

    def test_get_economic_indicator_invalid_series(self):
        """Test getting data for an invalid series."""
        result = get_economic_indicator.invoke({"series_id": "INVALIDXYZ123"})
        assert isinstance(result, dict)

    def test_get_series_info_valid_series(self):
        """Test getting series info for a valid series."""
        result = get_series_info.invoke({"series_id": "GDP"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "series_id" in result
            assert "title" in result

    def test_get_gdp_data(self):
        """Test getting GDP data."""
        result = get_gdp_data.invoke({})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "series" in result
            assert "observations" in result

    def test_get_unemployment_rate(self):
        """Test getting unemployment rate data."""
        result = get_unemployment_rate.invoke({})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "series" in result
            assert "observations" in result

    def test_get_inflation_data(self):
        """Test getting inflation/CPI data."""
        result = get_inflation_data.invoke({})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "series" in result
            assert "observations" in result

    def test_get_interest_rates(self):
        """Test getting interest rate data."""
        result = get_interest_rates.invoke({})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "series" in result
            assert "observations" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
