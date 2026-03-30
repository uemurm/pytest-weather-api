from typing import Any
import requests
import logging

logger = logging.getLogger(__name__)

class OpenWeatherClient():
    """
    Thin client for OpenWeather Current Weather Data API.

    Docs: https://openweathermap.org/current
    """
    def __init__(self, api_key: str, base_url: str, timeout_s: float):
        self.api_key = api_key
        self.base_url = base_url
        self.timeout_s = timeout_s

    def current_weather_by_city(self, city: str, country: str) -> dict[str, Any]:
        """
        Get current weather by city name, state code (only for the US), and ISO 3166 country code, which is deprecated, though.
        """
        q = f'{city},{country}'
        params: dict[str, Any] = {
            'q': q,
            'appid': self.api_key,
        }
        url = f'{self.base_url}/weather'
        logger.debug(f'Requesting weather with params: {params!r}')

        response = requests.get(url, params=params, timeout=self.timeout_s)
        response.raise_for_status()
        logger.info(f'Successfully retrieved weather data for {q}')

        return response.json()
