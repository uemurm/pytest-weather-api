from dataclasses import dataclass
import os
from dotenv import load_dotenv
import logging

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Settings:
    api_key: str
    base_url: str = 'https://api.openweathermap.org/data/2.5'
    timeout_s: float = 10.0


def load_settings() -> Settings:
    load_dotenv()

    base_url = os.getenv('OPENWEATHER_BASE_URL', Settings.base_url)
    api_key = os.getenv('OPENWEATHER_API_KEY')
    timeout_s = float(os.getenv('OPENWEATHER_TIMEOUT_S', 10.0))
    logger.debug(f'Loaded base_url: {base_url}')
    logger.warning(f'Using timeout: {timeout_s}')

    if not base_url.startswith('http'):
        raise ValueError(f'Invalid OPENWEATHER_BASE_URL: {base_url!r}')
    if not api_key:
        raise ValueError('OPENWEATHER_API_KEY is undefined')

    return Settings(base_url=base_url, api_key=api_key, timeout_s=timeout_s)
