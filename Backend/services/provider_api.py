"""Server-side configuration and HTTP requests for the two external APIs."""
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


load_dotenv(Path(__file__).resolve().parents[2] / ".env", interpolate=False)


class ProviderError(RuntimeError):
    """Safe to report without disclosing a request URL or a credential."""


def required_key(name):
    key = os.environ.get(name, "").strip()
    if not key:
        raise ProviderError(f"Set {name} in the server environment or the project .env file.")
    return key


def _get(url, params):
    try:
        response = requests.get(url, params=params, timeout=15, allow_redirects=False)
        if response.status_code == 200:
            return response.json()
    except (requests.RequestException, ValueError):
        # Requests errors can contain the full URL, including the provider key.
        pass
    raise ProviderError("External API request failed. Check service availability and credentials.")


def weather_data(city):
    return _get("https://api.openweathermap.org/data/2.5/weather", {
        "q": city,
        "appid": required_key("OPENWEATHER_API_KEY"),
    })


def serp_search(**params):
    return _get("https://serpapi.com/search.json", {
        **params,
        "api_key": required_key("SERPAPI_API_KEY"),
    })
