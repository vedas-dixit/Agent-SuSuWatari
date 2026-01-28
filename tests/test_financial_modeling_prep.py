"""Tests for Financial Modeling Prep tools."""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.financial_modeling_prep import (
    get_income_statement,
    get_balance_sheet,
    get_cash_flow_statement,
    get_company_profile_fmp,
    get_key_metrics,
)


class TestFinancialModelingPrep:
    """Test class for Financial Modeling Prep API tools."""

    def test_get_income_statement_valid_symbol(self):
        """Test getting income statement for a valid symbol."""
        result = get_income_statement.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "statements" in result

    def test_get_income_statement_quarterly(self):
        """Test getting quarterly income statement."""
        result = get_income_statement.invoke({"symbol": "MSFT", "period": "quarter", "limit": 4})
        assert isinstance(result, dict)

    def test_get_balance_sheet_valid_symbol(self):
        """Test getting balance sheet for a valid symbol."""
        result = get_balance_sheet.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "statements" in result

    def test_get_cash_flow_statement_valid_symbol(self):
        """Test getting cash flow statement for a valid symbol."""
        result = get_cash_flow_statement.invoke({"symbol": "GOOGL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "statements" in result

    def test_get_company_profile_fmp_valid_symbol(self):
        """Test getting company profile for a valid symbol."""
        result = get_company_profile_fmp.invoke({"symbol": "TSLA"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result or "company_name" in result

    def test_get_key_metrics_valid_symbol(self):
        """Test getting key metrics for a valid symbol."""
        result = get_key_metrics.invoke({"symbol": "AAPL"})
        assert isinstance(result, dict)
        if "error" not in result:
            assert "symbol" in result
            assert "metrics" in result

    def test_get_income_statement_invalid_symbol(self):
        """Test getting income statement for an invalid symbol."""
        result = get_income_statement.invoke({"symbol": "INVALIDXYZ123"})
        assert isinstance(result, dict)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
