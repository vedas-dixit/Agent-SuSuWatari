"""Pytest configuration and fixtures."""
import pytest
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture(scope="session")
def test_symbol():
    """Fixture providing a common test stock symbol."""
    return "AAPL"


@pytest.fixture(scope="session")
def test_symbols():
    """Fixture providing multiple test stock symbols."""
    return "AAPL,MSFT,GOOGL"
