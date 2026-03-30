import pytest

from weather_tests.config import Settings, load_settings
from weather_tests.client import OpenWeatherClient


@pytest.fixture(scope='session')
def settings() -> Settings:
    s = load_settings()
    if not s.api_key:
        pytest.skip('OPENWEATHER_API_KEY is not set')
    return s


@pytest.fixture(scope='session')
def client(settings: Settings) -> OpenWeatherClient:
    return OpenWeatherClient(
        api_key=settings.api_key,
        base_url=settings.base_url,
        timeout_s=settings.timeout_s,
    )
