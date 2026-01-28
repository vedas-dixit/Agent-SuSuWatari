"""FRED (Federal Reserve Economic Data) API tools for economic indicators."""
import os
import requests
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

FRED_KEY = os.getenv("FREDAPI")
BASE_URL = "https://api.stlouisfed.org/fred"


@tool
def get_economic_indicator(series_id: str, limit: int = 30) -> dict:
    """Get data for a specific FRED economic series.

    Args:
        series_id: FRED series ID (e.g., 'GDP', 'UNRATE', 'CPIAUCSL', 'FEDFUNDS')
        limit: Number of observations to return (default 30)

    Returns:
        Dictionary containing time series data for the economic indicator.

    Common series IDs:
        - GDP: Gross Domestic Product
        - UNRATE: Unemployment Rate
        - CPIAUCSL: Consumer Price Index (Inflation)
        - FEDFUNDS: Federal Funds Rate
        - DGS10: 10-Year Treasury Rate
        - MORTGAGE30US: 30-Year Mortgage Rate
        - HOUST: Housing Starts
        - INDPRO: Industrial Production Index
    """
    url = f"{BASE_URL}/series/observations"
    params = {
        "series_id": series_id,
        "api_key": FRED_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": limit
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - Series '{series_id}' may not exist"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error_message" in data:
        return {"error": data.get("error_message", f"No data found for series: {series_id}")}

    if "observations" not in data:
        return {"error": f"No data found for series: {series_id}"}

    observations = []
    for obs in data["observations"]:
        value = obs.get("value")
        if value != ".":
            observations.append({
                "date": obs.get("date"),
                "value": float(value) if value else None
            })

    return {
        "series_id": series_id,
        "observations": observations
    }


@tool
def get_series_info(series_id: str) -> dict:
    """Get metadata about a FRED series.

    Args:
        series_id: FRED series ID (e.g., 'GDP', 'UNRATE')

    Returns:
        Dictionary containing series title, frequency, units, and description.
    """
    url = f"{BASE_URL}/series"
    params = {
        "series_id": series_id,
        "api_key": FRED_KEY,
        "file_type": "json"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        return {"error": f"API error: {e.response.status_code} - Series '{series_id}' may not exist"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    if "error_message" in data:
        return {"error": data.get("error_message", f"No series info found for: {series_id}")}

    if "seriess" not in data or not data["seriess"]:
        return {"error": f"No series info found for: {series_id}"}

    series = data["seriess"][0]
    return {
        "series_id": series.get("id"),
        "title": series.get("title"),
        "frequency": series.get("frequency"),
        "units": series.get("units"),
        "seasonal_adjustment": series.get("seasonal_adjustment"),
        "last_updated": series.get("last_updated"),
        "notes": series.get("notes")
    }


@tool
def get_gdp_data(limit: int = 20) -> dict:
    """Get US GDP data.

    Args:
        limit: Number of observations to return (default 20)

    Returns:
        Dictionary containing quarterly GDP values.
    """
    url = f"{BASE_URL}/series/observations"
    params = {
        "series_id": "GDP",
        "api_key": FRED_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": limit
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "observations" not in data:
        return {"error": "No GDP data found"}

    observations = []
    for obs in data["observations"]:
        value = obs.get("value")
        if value != ".":
            observations.append({
                "date": obs.get("date"),
                "gdp_billions": float(value) if value else None
            })

    return {
        "series": "GDP",
        "description": "US Gross Domestic Product (Billions of Dollars)",
        "frequency": "Quarterly",
        "observations": observations
    }


@tool
def get_unemployment_rate(limit: int = 24) -> dict:
    """Get US unemployment rate data.

    Args:
        limit: Number of observations to return (default 24 months)

    Returns:
        Dictionary containing monthly unemployment rate values.
    """
    url = f"{BASE_URL}/series/observations"
    params = {
        "series_id": "UNRATE",
        "api_key": FRED_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": limit
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "observations" not in data:
        return {"error": "No unemployment data found"}

    observations = []
    for obs in data["observations"]:
        value = obs.get("value")
        if value != ".":
            observations.append({
                "date": obs.get("date"),
                "rate_percent": float(value) if value else None
            })

    return {
        "series": "UNRATE",
        "description": "US Unemployment Rate (%)",
        "frequency": "Monthly",
        "observations": observations
    }


@tool
def get_inflation_data(limit: int = 24) -> dict:
    """Get US Consumer Price Index (CPI) data for inflation tracking.

    Args:
        limit: Number of observations to return (default 24 months)

    Returns:
        Dictionary containing monthly CPI values.
    """
    url = f"{BASE_URL}/series/observations"
    params = {
        "series_id": "CPIAUCSL",
        "api_key": FRED_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": limit
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "observations" not in data:
        return {"error": "No CPI data found"}

    observations = []
    for obs in data["observations"]:
        value = obs.get("value")
        if value != ".":
            observations.append({
                "date": obs.get("date"),
                "cpi_index": float(value) if value else None
            })

    return {
        "series": "CPIAUCSL",
        "description": "Consumer Price Index for All Urban Consumers",
        "frequency": "Monthly",
        "observations": observations
    }


@tool
def get_interest_rates(limit: int = 30) -> dict:
    """Get Federal Funds Rate data.

    Args:
        limit: Number of observations to return (default 30)

    Returns:
        Dictionary containing Federal Funds Rate values.
    """
    url = f"{BASE_URL}/series/observations"
    params = {
        "series_id": "FEDFUNDS",
        "api_key": FRED_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": limit
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "observations" not in data:
        return {"error": "No interest rate data found"}

    observations = []
    for obs in data["observations"]:
        value = obs.get("value")
        if value != ".":
            observations.append({
                "date": obs.get("date"),
                "rate_percent": float(value) if value else None
            })

    return {
        "series": "FEDFUNDS",
        "description": "Federal Funds Effective Rate (%)",
        "frequency": "Monthly",
        "observations": observations
    }
