"""Financial Modeling Prep API tools for financial statements and data."""
import os
import requests
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

FMP_KEY = os.getenv("FinancialModelingPrep")
BASE_URL = "https://financialmodelingprep.com/api/v3"


@tool
def get_income_statement(symbol: str, period: str = "annual", limit: int = 5) -> dict:
    """Get income statement for a company.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        period: 'annual' or 'quarter'
        limit: Number of periods to return (default 5)

    Returns:
        Dictionary containing revenue, net income, gross profit, and other income metrics.
    """
    url = f"{BASE_URL}/income-statement/{symbol}"
    params = {
        "period": period,
        "limit": limit,
        "apikey": FMP_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if not data:
        return {"error": f"No income statement data found for symbol: {symbol}"}

    statements = []
    for stmt in data:
        statements.append({
            "date": stmt.get("date"),
            "revenue": stmt.get("revenue"),
            "gross_profit": stmt.get("grossProfit"),
            "operating_income": stmt.get("operatingIncome"),
            "net_income": stmt.get("netIncome"),
            "eps": stmt.get("eps"),
            "eps_diluted": stmt.get("epsdiluted"),
            "gross_profit_ratio": stmt.get("grossProfitRatio"),
            "operating_income_ratio": stmt.get("operatingIncomeRatio"),
            "net_income_ratio": stmt.get("netIncomeRatio")
        })

    return {"symbol": symbol, "period": period, "statements": statements}


@tool
def get_balance_sheet(symbol: str, period: str = "annual", limit: int = 5) -> dict:
    """Get balance sheet for a company.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        period: 'annual' or 'quarter'
        limit: Number of periods to return (default 5)

    Returns:
        Dictionary containing assets, liabilities, and equity data.
    """
    url = f"{BASE_URL}/balance-sheet-statement/{symbol}"
    params = {
        "period": period,
        "limit": limit,
        "apikey": FMP_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if not data:
        return {"error": f"No balance sheet data found for symbol: {symbol}"}

    statements = []
    for stmt in data:
        statements.append({
            "date": stmt.get("date"),
            "total_assets": stmt.get("totalAssets"),
            "total_liabilities": stmt.get("totalLiabilities"),
            "total_equity": stmt.get("totalStockholdersEquity"),
            "cash": stmt.get("cashAndCashEquivalents"),
            "total_debt": stmt.get("totalDebt"),
            "net_debt": stmt.get("netDebt"),
            "total_current_assets": stmt.get("totalCurrentAssets"),
            "total_current_liabilities": stmt.get("totalCurrentLiabilities"),
            "retained_earnings": stmt.get("retainedEarnings")
        })

    return {"symbol": symbol, "period": period, "statements": statements}


@tool
def get_cash_flow_statement(symbol: str, period: str = "annual", limit: int = 5) -> dict:
    """Get cash flow statement for a company.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        period: 'annual' or 'quarter'
        limit: Number of periods to return (default 5)

    Returns:
        Dictionary containing operating, investing, and financing cash flows.
    """
    url = f"{BASE_URL}/cash-flow-statement/{symbol}"
    params = {
        "period": period,
        "limit": limit,
        "apikey": FMP_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if not data:
        return {"error": f"No cash flow data found for symbol: {symbol}"}

    statements = []
    for stmt in data:
        statements.append({
            "date": stmt.get("date"),
            "operating_cash_flow": stmt.get("operatingCashFlow"),
            "investing_cash_flow": stmt.get("netCashUsedForInvestingActivites"),
            "financing_cash_flow": stmt.get("netCashUsedProvidedByFinancingActivities"),
            "free_cash_flow": stmt.get("freeCashFlow"),
            "capital_expenditure": stmt.get("capitalExpenditure"),
            "dividends_paid": stmt.get("dividendsPaid"),
            "stock_repurchased": stmt.get("commonStockRepurchased"),
            "net_change_in_cash": stmt.get("netChangeInCash")
        })

    return {"symbol": symbol, "period": period, "statements": statements}


@tool
def get_company_profile_fmp(symbol: str) -> dict:
    """Get detailed company profile from Financial Modeling Prep.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

    Returns:
        Dictionary containing company details, sector, industry, and key metrics.
    """
    url = f"{BASE_URL}/profile/{symbol}"
    params = {"apikey": FMP_KEY}
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if not data:
        return {"error": f"No company profile found for symbol: {symbol}"}

    profile = data[0]
    return {
        "symbol": profile.get("symbol"),
        "company_name": profile.get("companyName"),
        "price": profile.get("price"),
        "market_cap": profile.get("mktCap"),
        "sector": profile.get("sector"),
        "industry": profile.get("industry"),
        "description": profile.get("description"),
        "ceo": profile.get("ceo"),
        "website": profile.get("website"),
        "exchange": profile.get("exchangeShortName"),
        "country": profile.get("country"),
        "full_time_employees": profile.get("fullTimeEmployees"),
        "ipo_date": profile.get("ipoDate")
    }


@tool
def get_key_metrics(symbol: str, period: str = "annual", limit: int = 5) -> dict:
    """Get key financial metrics for a company.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        period: 'annual' or 'quarter'
        limit: Number of periods to return (default 5)

    Returns:
        Dictionary containing key metrics like ROE, ROA, debt ratios, etc.
    """
    url = f"{BASE_URL}/key-metrics/{symbol}"
    params = {
        "period": period,
        "limit": limit,
        "apikey": FMP_KEY
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - This endpoint may require a paid plan"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if not data:
        return {"error": f"No key metrics found for symbol: {symbol}"}

    metrics = []
    for m in data:
        metrics.append({
            "date": m.get("date"),
            "revenue_per_share": m.get("revenuePerShare"),
            "net_income_per_share": m.get("netIncomePerShare"),
            "free_cash_flow_per_share": m.get("freeCashFlowPerShare"),
            "book_value_per_share": m.get("bookValuePerShare"),
            "pe_ratio": m.get("peRatio"),
            "price_to_book": m.get("pbRatio"),
            "price_to_sales": m.get("priceToSalesRatio"),
            "roe": m.get("roe"),
            "roa": m.get("returnOnTangibleAssets"),
            "debt_to_equity": m.get("debtToEquity"),
            "current_ratio": m.get("currentRatio"),
            "dividend_yield": m.get("dividendYield")
        })

    return {"symbol": symbol, "period": period, "metrics": metrics}
