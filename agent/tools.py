import httpx
from langchain_core.tools import tool

@tool
def fetch_country_data(country: str) -> dict:
    """Fetch country info from REST API"""
    url = f"https://restcountries.com/v3.1/name/{country}"
    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()
        return response.json()[0]
    except httpx.HTTPStatusError:
        return {"error": f"Country '{country}' not found"}
    except Exception as e:
        return {"error": str(e)}